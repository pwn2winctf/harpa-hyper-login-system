OPENQASM 2.0;
include "qelib1.inc";
qreg anc[1];
qreg b[6];
creg canc[1];



// [HS] End.
h b[1];
ccx anc[0],b[0],b[1];
h b[1];
// CCZ
ccx anc[0],b[0],b[1];
cx anc[0],b[0];
cu1(-pi) anc[0],b[0];
cx anc[0],b[0];
cu1(-pi) anc[0],b[0];
// c-RZZ
cu3(0.368155394216541,-3*pi/2,-pi/2) anc[0],b[0];
// c-RX
ccx anc[0],b[0],b[1];
cx anc[0],b[0];
cu1(-1.25314567193183) anc[0],b[0];
cx anc[0],b[0];
cu1(-1.25314567193183) anc[0],b[0];
// c-RZZ
cx anc[0],b[0];
cu1(-pi) anc[0],b[0];
cx anc[0],b[0];
cu1(-pi) anc[0],b[0];
// c-RZZ
cu3(-0.392699073642769,-3*pi/2,-pi/2) anc[0],b[0];
// c-RX
cx anc[0],b[1];
cu1(0.246854280737079) anc[0],b[1];
cx anc[0],b[1];
cu1(0.246854280737079) anc[0],b[1];
// c-RZZ
// c-sqrt(X)
cx anc[0],b[1];
cz anc[0],b[1];
h b[1];
t b[1];
tdg anc[0];
cx anc[0],b[1];
tdg b[1];
h b[1];
cx anc[0],b[1];
cu1(-pi) anc[0],b[1];
cx anc[0],b[1];
cu1(-pi) anc[0],b[1];
// c-RZZ
cu3(1.93895172418026,-3*pi/2,-pi/2) anc[0],b[1];
// c-RX
h b[1];
ccx anc[0],b[0],b[1];
h b[1];
// CCZ
// [HS] Start.





// [HS] End.
h b[3];
ccx anc[0],b[2],b[3];
h b[3];
// CCZ
ccx anc[0],b[2],b[3];
cx anc[0],b[2];
cu1(-pi) anc[0],b[2];
cx anc[0],b[2];
cu1(-pi) anc[0],b[2];
// c-RZZ
cu3(0.196349543768511,-3*pi/2,-pi/2) anc[0],b[2];
// c-RX
ccx anc[0],b[2],b[3];
cx anc[0],b[2];
cu1(-1.29609713039698) anc[0],b[2];
cx anc[0],b[2];
cu1(-1.29609713039698) anc[0],b[2];
// c-RZZ
cx anc[0],b[2];
cu1(-pi) anc[0],b[2];
cx anc[0],b[2];
cu1(-pi) anc[0],b[2];
// c-RZZ
cu3(0.196349543590338,-3*pi/2,-pi/2) anc[0],b[2];
// c-RX
cx anc[0],b[3];
cu1(0.203902811595073) anc[0],b[3];
cx anc[0],b[3];
cu1(0.203902811595073) anc[0],b[3];
// c-RZZ
// c-sqrt(X)
cx anc[0],b[3];
cz anc[0],b[3];
h b[3];
t b[3];
tdg anc[0];
cx anc[0],b[3];
tdg b[3];
h b[3];
cx anc[0],b[3];
cu1(-pi) anc[0],b[3];
cx anc[0],b[3];
cu1(-pi) anc[0],b[3];
// c-RZZ
cu3(1.00629140127289,-3*pi/2,-pi/2) anc[0],b[3];
// c-RX
h b[3];
ccx anc[0],b[2],b[3];
h b[3];
// CCZ
// [HS] Start.



// [HS] End.
h b[5];
ccx anc[0],b[4],b[5];
h b[5];
// CCZ
ccx anc[0],b[4],b[5];
cx anc[0],b[4];
cu1(-pi) anc[0],b[4];
cx anc[0],b[4];
cu1(-pi) anc[0],b[4];
// c-RZZ
cu3(-0.294524303794465,-3*pi/2,-pi/2) anc[0],b[4];
// c-RX
ccx anc[0],b[4],b[5];
cx anc[0],b[4];
cu1(-1.27155346041333) anc[0],b[4];
cx anc[0],b[4];
cu1(-1.27155346041333) anc[0],b[4];
// c-RZZ
cx anc[0],b[4];
cu1(-pi) anc[0],b[4];
cx anc[0],b[4];
cu1(-pi) anc[0],b[4];
// c-RZZ
cu3(-0.294524304705957,-3*pi/2,-pi/2) anc[0],b[4];
// c-RX
cx anc[0],b[5];
cu1(0.228446532247664) anc[0],b[5];
cx anc[0],b[5];
cu1(0.228446532247664) anc[0],b[5];
// c-RZZ
// c-sqrt(X)
cx anc[0],b[5];
cz anc[0],b[5];
h b[5];
t b[5];
tdg anc[0];
cx anc[0],b[5];
tdg b[5];
h b[5];
cx anc[0],b[5];
cu1(-pi) anc[0],b[5];
cx anc[0],b[5];
cu1(-pi) anc[0],b[5];
// c-RZZ
cu3(1.10446617486086,-3*pi/2,-pi/2) anc[0],b[5];
// c-RX
h b[5];
ccx anc[0],b[4],b[5];
h b[5];
// CCZ
// [HS] Start.
