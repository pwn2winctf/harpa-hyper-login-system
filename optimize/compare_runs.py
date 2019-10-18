import qiskit
import numpy as np
from scipy.linalg import expm, logm, norm

def get_circuit(code):
    c = qiskit.load_qasm_string(code)
    return c

def get_unitary(code):
    if isinstance(code,str):
        code = get_circuit(code)
    un = qiskit.Aer.get_backend('unitary_simulator')
    return qiskit.execute(code,un).result().get_unitary()

def get_A(U):
    return (-1.j*logm(U[1::2,1::2])).real/(2*np.pi)*2**8

def kron_sum(*args):
    if len(args)>2:
        return kron_sum(args[0],kron_sum(*args[1:]))
    a,b = args
    a_expanded = np.kron(a, np.eye(b.shape[0]))
    b_expanded = np.kron(np.eye(a.shape[0]), b)
    return a_expanded+b_expanded

def load_code_txt(filename):
    return open(filename).read()

def change_registers(code, i):
    code = code.replace('qreg b[2];','qreg b[8];')
    code = code.replace('b[0]',f'b[{2*i}]')
    code = code.replace('b[1]',f'b[{2*i+1}]')
    return code


if __name__=='__main__':
    As = []
    Us = []
    for i in range(3):
        fname = f'../optimized/U1_{i}.qasm'
        code = load_code_txt(fname)
        unit = get_unitary(code)
        Us.append(unit.copy())
        #print(f"UShape = {unit.shape}")
        A = get_A(unit)
        As.append(A.copy())
        #print(A)

        code = change_registers(code,i)
        unit1 = get_unitary(code)
        #print(f"UShape = {unit.shape}")
        An = get_A(unit1)
        recA = np.kron( np.eye(4**(3-i)), np.kron(A, np.eye(4**i)))
        recU = np.kron( np.eye(4**(3-i)), np.kron(unit[1::2,1::2],np.eye(4**i)))
        print(f"recnorm = {norm(recA-An)}")
        print(f"unitnorm = {norm(recU-unit1[1::2,1::2])}")
        #print(An[::4**i,::4**i][:4,:4])
   
    print(As)
    fname = '../optimized/temp.qasm'
    code = load_code_txt(fname)
    unit = get_unitary(code)
    A = get_A(unit)
    Ap = kron_sum(As[2],As[1],As[0])
    print(f'total norm = {norm(A-Ap)}')
    unitP = np.kron(Us[2][1::2,1::2],np.kron(Us[1][1::2,1::2],Us[0][1::2,1::2]))
    print(f'unit norm = {norm(unit[1::2,1::2]-unitP)}')



