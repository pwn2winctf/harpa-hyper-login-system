import numpy as np
opts = [
        'h b[{p1}];',
        'cx {creg}[{i}], b[{p1}];',
        'ccx {creg}[{i}], b[{p1}], b[{p2}];',
        'cz {creg}[{i}], b[{p1}];',
        'cu1(pi) {creg}[{i}], b[{p1}];\ncu1(-pi) {creg}[{i}], b[{p1}];',
        'ch b[{p1}], b[{p2}];',
        ('ch b[{p1}], b[{p2}];\n'
        'cu3(0.412312561231198, -3*pi/2, -pi/2) {creg}[{i}], b[{p2}];\n'
        'cu1(-1.315689436019364) {creg}[{i}], b[{p1}];\n'
        'cu1(1.315689436019364) {creg}[{i}], b[{p1}];\n'
        'cu3(0.412312561231198, pi/2, 3*pi/2) {creg}[{i}], b[{p2}];\n'
        'ch b[{p1}], b[{p2}];')
        ]

creg = 'q3'

def gen_stub(num_instructions = 50, max_qbits=8, i=None):
    instructions = []
    for _ in range(num_instructions):
        p1 = np.random.randint(0,max_qbits)
        p2 = np.random.randint(0,max_qbits)
        while p1==p2:
            p2 = np.random.randint(0,max_qbits)

        params = {'p1': p1, 'p2': p2, 'i': i, 'creg': creg}
        instructions.append(np.random.choice(opts).format(**params))
    instructions = instructions + instructions[::-1]
    return instructions



np.random.seed(0)

filler = [ [gen_stub(100,20,i) for _ in range(4)] for i in range(8)]
