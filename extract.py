import numpy as np
import qiskit

Ab = .25 * np.array( [[15, 9, 5, -3], [9, 15, 3, -5], [5, 3, 15, -9], [-3, -5, -9, 15]])

eigvals,eigvec = np.linalg.eigh(Ab)
def get_mat(eigs):
    return eigvec @ np.diag(eigs) @ eigvec.T.conj()


A0 = get_mat([1,1,32,2])
A1 = get_mat([1,128,1,16])
A2 = get_mat([1,8,1,64])

print(A0)
print(A1)
print(A2)

def get_circuit(code):
    c = qiskit.load_qasm_file(code)
    return c


def get_unitary(code):
    if isinstance(code,str):
        code = get_circuit(code)
    un = qiskit.Aer.get_backend('unitary_simulator')
    return qiskit.execute(code,un).result().get_unitary()


def get_A(U):
    return (-1.j*logm(U[1::2,1::2])).real/(2*np.pi)*2**8


def get_empty_circ():
    q = qiskit.QuantumRegister(2)
    c = qiskit.QuantumCircuit(q)
    return q,c
