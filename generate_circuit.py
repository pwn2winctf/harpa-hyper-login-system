#!/usr/bin/python3

import numpy as np
from functools import partial
import gen_filler as gf


DEBUG = False

circuit = []

t0 = '2*pi'
t0_num = 2*np.pi

rot_r = 14

size_C = 8
size_M = 16
size_L = 10
size_B = 20

mreg = 'q5'
lreg = 'q4'
creg = 'q3'
breg = 'q2'
ancilla = 'q1'
cancilla = 'c1'

classical = 'c2'

def declare():
    ret = [
f'''creg {cancilla}[1];
creg {classical}[{size_B}];
qreg {ancilla}[1];
qreg {breg}[{size_B}];
qreg {creg}[{size_C}];
qreg {lreg}[{size_L}];
qreg {mreg}[{size_M}];''']

    if DEBUG:
        ret.append('creg {classical}[{size_B}];'.format(classical=classical,size_B=size_B))
    return debug_msg(ret,'DECLARE')

def set_b():
    ret = ['include "converted_input.inc";']
    if DEBUG:
        ret = ['h b[0];']
    return ret

def debug_msg(code,gate_name):
    if DEBUG:
        code = ['//{}_BEGIN'.format(gate_name)] + code + ['//{}_END\n'.format(gate_name)]
    return code

def qreg_el(reg,index):
    return '{}[{}]'.format(reg,index)

def haddamard(qreg,num):
    return ['h {}[{}];'.format(qreg,i) for i in range(num)]


def crzz_gate(theta, ctrl, target):
    args = {'ctrl':ctrl,'target':target,'theta':theta}

    ret =  ['cu1({theta}) {ctrl},{target};'.format(**args),
            'cx {ctrl},{target};'.format(**args),
            'cu1({theta}) {ctrl},{target};'.format(**args),
            'cx {ctrl},{target};'.format(**args),
           ]

    return debug_msg(ret,'CRZZ')

def cry_gate(theta,ctrl,target):
    args = {'ctrl':ctrl,'target':target,'theta':theta}

    ret = ['cu3({theta},0,0) {ctrl},{target};'.format(**args) ]

    return debug_msg(ret,'CRY')


def ccrz(theta,ctrl1,ctrl2,target):
    args = {'ctrl1':ctrl1, 'ctrl2':ctrl2, 'target':target,
            'theta2':theta/2, 'ntheta2':-theta/2}

    ret =  ['cx {ctrl1},{ctrl2};'.format(**args),
            'crz({ntheta2}) {ctrl2},{target};'.format(**args),
            'cx {ctrl1},{ctrl2};'.format(**args),
            'crz({theta2}) {ctrl2},{target};'.format(**args),
            'crz({theta2}) {ctrl1},{target};'.format(**args),
           ]

    return debug_msg(ret,'CCRZ')

def setup_C():
    ret =  haddamard(creg,size_C)
    return debug_msg(ret,'SETUP_C')

def setup_L_M(inverse=False):
    sign = '-' if inverse else ''

    ret = haddamard(mreg, size_M)
    ret.extend(haddamard(lreg, size_L))
    for m in range(size_M):
        theta = sign + t0 + '/{}'.format( 2**(size_M - m))
        ret.extend(crzz_gate(theta,
                             qreg_el(mreg,m),
                             qreg_el(lreg,size_L-1)
                            )
                  )

    return debug_msg(ret,'SETUP_L_M')


def iqft(qreg,size_gate,inverse=False):
    ret = []
    sign = '' if inverse else '-'
    args = {'ctrl':'','sign':sign,'power':'','target':''}
    for j in range(size_gate):
        args['ctrl'] = qreg_el(qreg,j)
        ret.append('h {ctrl};'.format(**args))
        for k in range(j+1,size_gate):
            args['power'] = 2**(k-j)
            args['target']=qreg_el(qreg,k)
            ret.append('cu1({sign}pi/{power}) {ctrl},{target};'.format(**args))

    return debug_msg(ret,'IQFT')

def rot_anc():
    ret=[]
    for i in range(size_L):
        theta = '{}*pi'.format(2**(size_L-i-rot_r))
        ret.extend(cry_gate(theta,qreg_el(lreg,i),qreg_el(ancilla,0)))

    return debug_msg(ret,'ROT_ANC')


def m_block(u,v,ctrl1,ctrl2,inverse=False):
    t = t0_num/(2**(u+v-size_M))
    t = -t if inverse else t
    ret = []
    for j in range(size_M):
        t_local = t/(2**(j+1))
        ret.extend(ccrz(t_local,ctrl1,ctrl2,qreg_el(mreg,j)))

    return debug_msg(ret,f'M_BLOCK_{u}_{v}')

def g_block(kl,inverse=False):
    ret = []
    for i in range(size_C):
        u = size_L - kl
        v = size_C - i
        ctrl1 = qreg_el(lreg, kl)
        ctrl2 = qreg_el(creg, i)
        ret.extend(m_block(u,v,ctrl1,ctrl2,inverse))

    return debug_msg(ret,'G_BLOCK')

def eig_inv(inverse=False):
    ret = []
    for kl in range(size_L):
        ret.extend(g_block(kl,inverse))
    return debug_msg(ret,'EIG_INV')



def get_code(i,m,inverse):
    if inverse:
        f = open(f'./optimized/U{2**i}_{m}_inv.qasm')
    else:
        f = open(f'./optimized/U{2**i}_{m}.qasm')

    for _ in range(5):
        _ = f.readline()


    out = []
    for l in f.readlines():
        if l.startswith('//'):
            continue
        out.append(
            l.replace('anc[0]',f'{creg}[{i}]')\
            .replace('b[0]',f'{breg}[{2*m}]')\
            .replace('b[1]',f'{breg}[{2*m+1}]')\
            .strip()
            )
    return out



def main_operator(inverse=False):
    ret = []
    for i in range(size_C):
        ret.extend(gf.filler[i][0])
        ret += get_code(i,0,inverse)
        ret.extend(gf.filler[i][1])
        ret += get_code(i,1,inverse)
        ret.extend(gf.filler[i][2])
        ret += get_code(i,2,inverse)
        ret.extend(gf.filler[i][3])

    return debug_msg(ret,'MAIN_OPERATOR')


def compute():
    ret = []
    ret.extend(setup_C())
    ret.extend(setup_L_M())
    ret.extend(main_operator())
    ret.extend(iqft(creg,size_C))
    ret.extend(eig_inv())
    return debug_msg(ret,'COMPUTE')

def uncompute():
    ret = []
    ret.extend(setup_C())
    ret.extend(setup_L_M(inverse=True))
    ret.extend(main_operator(inverse=True))
    ret.extend(iqft(creg,size_C,inverse=True))
    ret.extend(eig_inv(inverse=True))
    return debug_msg(list(reversed(ret)),'UNCOMPUTE')

def measure():
    ret = []
    for i in range(size_B):
        ret.append(f'measure {breg}[{i}] -> {classical}[{i}]')
    ret.append(f'measure {ancilla}[0] -> {cancilla}[0];')
    return ret

def compose_circuit():
    ret = [ 'OPENQASM 2.0;',
            'include "qelib1.inc";',
            ]
    ret.extend(declare())
    ret.extend(set_b())
    ret.extend(compute())
    ret.extend(rot_anc())
    ret.extend(uncompute())
    ret.extend(measure())
    return ret



if __name__=='__main__':
    with open('chall.qasm','w') as f:
        f.write('\n'.join(compose_circuit()))

