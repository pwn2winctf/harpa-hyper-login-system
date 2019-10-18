import typing
import qiskit
import numpy as np
import scipy.linalg as la

import hhl4x4.custom_gates.hhl4x4

QubitType = typing.Tuple[qiskit.QuantumRegister, int]

MAX_POWER = 8

def hamiltonian_error(power: int, display_digit: int, A):
    """Generate and return a function that will be given to the optimiser.

    The returned function will compute the error between the ideal unitary
    matrix (raised to the given power) and the simulated one with the set
    a parameters given by the optimizer.https://arxiv.org/abs/1110.2232v2

    :param power: the power we want to simulate.
    """

    def ret(params: typing.Sequence[float]) -> float:
        """Computes the error between the ideal matrix and the simulated one.

        :param params: parameters used in the quantum circuit.
        :return: the 2-norm distance between the ideal matrix and the simulated
        one.
        """
        list_format = ','.join(
            ["{: ." + str(display_digit) + "f}" for i in range(len(params))])
        print(("Computing U^{:<2} error with [" + list_format + "]: ").format(
            2 ** power, *params), end='')

        def swap(U):
            """Change the quantum gate representation.

            Qiskit uses a different endianness which change the unitary matrices
            representing quantum gates. This function takes a quantum gate "as
            we are used to represent them" and transform it "as Qiskit
            represents them".

            :param U: the matrix to change.
            :return: the adapted matrix.
            """
            from copy import deepcopy
            cpy = deepcopy(U)
            cpy[[1, 2], :] = cpy[[2, 1], :]
            cpy[:, [1, 2]] = cpy[:, [2, 1]]
            return cpy

        ancilla = qiskit.QuantumRegister(1)
        b = qiskit.QuantumRegister(2)
        classical = qiskit.ClassicalRegister(1)

        circuit = qiskit.QuantumCircuit(ancilla, b, classical)

        circuit.hamiltonian4x4(ancilla[0], b, params).inverse()

        unitary_sim = qiskit.Aer.get_backend('unitary_simulator')
        res = qiskit.execute([circuit], unitary_sim).result()
        unitary = res.get_unitary()

        t0 = 2 * np.pi
        expA = (la.expm(-1.j * A * t0 * (2 ** power / 2**MAX_POWER)))
        unit = unitary[1::2, 1::2]
        np.set_printoptions(precision=2)
        err = la.norm(unit - expA)
        print("{: g}".format(err), end='\r', flush=True)
        return err

    return ret


def main():
    # Optimise!
    import scipy.optimize as opt
    import argparse

    Ab = .25 * np.array(
        [[15, 9, 5, -3], [9, 15, 3, -5], [5, 3, 15, -9], [-3, -5, -9, 15]])
    eigvals,eigvec = np.linalg.eigh(Ab)
    def get_mat(eigs):
        return eigvec @ np.diag(eigs) @ eigvec.T.conj()


    A0b = get_mat([1,1,32,2])
    A1b = get_mat([1,32,1,16])
    A2b = get_mat([1,8,1,32])


    A0 = np.array(
         [[ 9., 8., -7.5, 7.5],
          [ 8., 9., -7.5, 7.5],
          [-7.5, -7.5, 9., -8.],
          [ 7.5, 7.5, -8., 9.]])

    A1 = np.array(
         [[ 12.5, -4., 11.5, 4.],
          [ -4., 12.5, -4., -11.5],
          [ 11.5, -4., 12.5,  4.],
          [ 4., -11.5,  4.,  12.5]])

    A2 = np.array(
         [[ 10.5,   6., 9.5, -6.],
          [ 6. ,  10.5,  6.,  -9.5],
          [ 9.5,   6., 10.5, -6. ],
          [-6. , -9.5, -6.,   10.5]])

    t0 = 2 * np.pi
    for i,A in zip([1,2],[A1,A2,A0]):
        msg = f"Optimizing matrix {i}\n"
        print(msg)
        for power in range(MAX_POWER):
            opt_res = opt.minimize(hamiltonian_error(power, 8, A),
                                [0.2, 0.38, 0.98, 1.88, 0.59],
                                tol=1e-6,
                                options={"maxiter": 50})

            ancilla = qiskit.QuantumRegister(1,name='anc')
            b = qiskit.QuantumRegister(2,name='b')
            classical = qiskit.ClassicalRegister(1,name='canc')

            circuit = qiskit.QuantumCircuit(ancilla, b, classical)
            circuit.hamiltonian4x4(ancilla[0], b, opt_res.x).inverse()
            with open(f'../optimized/U{2**power}_{i}.qasm','w') as f:
                f.write(circuit.qasm())

            unitary_sim = qiskit.Aer.get_backend('unitary_simulator')
            res = qiskit.execute([circuit], unitary_sim).result()
            unitary = res.get_unitary()
            unit = unitary[1::2, 1::2]
            recA = (la.logm(unit)*1.j)/t0*2**(MAX_POWER-power)

            print()
            print("Norm direct: {}".format(la.norm(recA-A)))



            circuit = qiskit.QuantumCircuit(ancilla, b, classical)
            circuit.hamiltonian4x4(ancilla[0], b, opt_res.x)
            with open(f'../optimized/U{2**power}_{i}_inv.qasm','w') as f:
                f.write(circuit.qasm())

            unitary_sim = qiskit.Aer.get_backend('unitary_simulator')
            res = qiskit.execute([circuit], unitary_sim).result()
            unitary = res.get_unitary()
            unit = unitary[1::2, 1::2]
            recA = (la.logm(unit)*1.j)/t0*2**(MAX_POWER-power)

            print("Norm inverse: {}".format(la.norm(recA-(-A))))


if __name__ == '__main__':
    main()
