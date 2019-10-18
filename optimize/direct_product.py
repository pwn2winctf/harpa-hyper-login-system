#import qtoolkit.solovay_kitaev.maths.generation.unitary as u
from scipy.linalg import logm, expm, norm
import numpy as np

BLOCK_BITS = 4
BLOCK_SIZE = 2**BLOCK_BITS
BLOCK_EL = BLOCK_SIZE**2
NBITS = 8
STATE_SIZE = 2**NBITS

pwd = 'CTF-BR{N0_mor3_LIn3aR_SysTeMs_to_SOlvePlz}'[::-1]
encoding_dict = { c:'{:06b}'.format(v) for v,c in enumerate('ABCDEFGHIJKLMNOPQRSTUVXWYZabcdefghijklmnopqrstuvxwyz01234567{}-_')}

def encode_string(s):
    return ''.join(encoding_dict[c] for c in s )

def gen_keys(enc_s):
    if len(enc_s)<BLOCK_EL: enc_s +='0'*(BLOCK_EL-len(enc_s))
    #return ['0'*16 for _ in range(16)]
    return [enc_s[i:i+BLOCK_SIZE] for i in range(0,BLOCK_EL,BLOCK_SIZE)]

def get_states(keys,otp):
    return [[otp[int(v)][j][kn] for j,v in enumerate(k)] for kn,k in enumerate(keys)]

Ab = .25 * np.array([[15, 9, 5, -3], [9, 15, 3, -5], [5, 3, 15, -9], [-3, -5, -9, 15]])

eigvals,eigvec = np.linalg.eigh(Ab)
print(eigvals)

def get_mat(eigs):
    global eigvec
    return eigvec @ np.diag(eigs) @ eigvec.T.conj()


A0 = get_mat([1,1,32,2])
A1 = get_mat([1,32,1,16])
A2 = get_mat([1,8,1,32])

print(A0)
print(A1)
print(A2)

def kron_sum(*args):
    if len(args)>2:
        return kron_sum(args[0],kron_sum(*args[1:]))
    a,b = args
    a_expanded = np.kron(a, np.eye(b.shape[0]))
    b_expanded = np.kron(np.eye(a.shape[0]), b)
    return a_expanded+b_expanded

expected_exp = kron_sum(A2,A1,A0)
gen_A = expected_exp[:16,:16]

keys = gen_keys(encode_string(pwd))

mask_val = 1.412590135*np.log(2)
def gen_otp(keys,gen_A):
    otp = np.zeros((2,16,16))
    for i in range(16):
        print(keys[i])
        for j in range(16):
            while True:
                r = np.random.choice(np.unique(expected_exp.ravel()))
                if r!=expected_exp[i,j]:
                    break
            r *= mask_val
            if keys[i][j]=='0':
                otp[0][j][i] = expected_exp[i,j]*mask_val
                otp[1][j][i] = r
                if keys[j][i]=='0':
                    otp[1][i][j]=r
                else:
                    otp[0][i][j]=r
                continue
            if keys[i][j]=='1':
                otp[1][j][i] = expected_exp[i,j]*mask_val
                otp[0][j][i] = r
                if keys[j][i]=='0':
                    otp[1][i][j]=r
                else:
                    otp[0][i][j]=r
                continue
            print("Error!")
    np.savetxt('../otp/otp0.csv',otp[0],delimiter=',')
    np.savetxt('../otp/otp1.csv',otp[1],delimiter=',')
    return otp


otp = gen_otp(keys, gen_A)
assert(sum(sum(otp[0]==otp[1]))==0)
states = np.array(get_states(keys,otp))
print(states-gen_A*mask_val)
