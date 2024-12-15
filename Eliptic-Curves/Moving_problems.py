def bsgs_ecdlp(P, Q, E, m = -1):
    if Q == E((0, 1, 0)):
        return P.order()
    if Q == P:
        return 1
    if m == -1:
        m = ceil(sqrt(P.order()))
    print("order of algo:", m)
    lookup_table = {j*P: j for j in range(m)}
    for i in range(m):
        temp = Q - (i*m)*P
        if temp in lookup_table:
            return (i*m + lookup_table[temp]) % P.order()
    return None

def pohlig_hellman_ec(base,a,phi_p,f):
#solves base^x = a mod p
    l = len(f)
    
    ord = phi_p
    l=[0]*len(f)
    
    for i,(pi,ri) in enumerate(f):
        for j in range(ri):
            c=bsgs(base*(ord//pi),(a-(base*l[i]))*(ord//pi**(j+1)),(0,pi),operation='+')
            l[i] += c*(pi**j)
            
    return crt(l,[pi**ri for pi,ri in f])

def gen_shared_secret(P, n):
    S = n*P
    return S.xy()[0]

# Curve params
p = 99061670249353652702595159229088680425828208953931838069069584252923270946291
a = 1
b = 4

# Define curve
E = EllipticCurve(GF(p), [a, b])

# Protect against Pohlig-Hellman Algorithm
phi = E.order()
f = []
for i in factor(phi):
    if i[0]<210071842937040101:
        f.append(i)

# Create generator
G = E([43190960452218023575787899214023014938926631792651638044680168600989609069200, 20971936269255296908588589778128791635639992476076894152303569022736123671173])

A = E.lift_x(87360200456784002948566700858113190957688355783112995047798140117594305287669)
B = E.lift_x(6082896373499126624029343293750138460137531774473450341235217699497602895121)

start_time = time.time()
n_a = pohlig_hellman_ec(G,A,phi,f)
print("Time Taken for pohlig hellman", time.time()-start_time)

secret = gen_shared_secret(B,n_a)

def mov_attack(a,b,p,gx,gy,ax):
    F = GF(p)
    E = EllipticCurve(F,[a,b])
    order = E.order()

    k = 1 
    while k<100:
        if ((p**k)-1)%order == 0:
            break
        k += 1
    print(k)
    
    Fy = GF(p^k,'y')
    Ee = EllipticCurve(Fy,[a,b])

    P = E((gx,gy))
    xP = E.lift_x(ax)

    Pe = Ee(P)
    xPe = Ee(xP)

    R = Ee.random_point()
    m = R.order()
    d = gcd(m, P.order())
    print(d)
    Q = (m//d)*R

    assert P.order()/Q.order() in ZZ
    assert P.order() == Q.order()

    n = P.order()
    print('computing pairings')
    alpha = Pe.weil_pairing(Q,n)
    beta = xPe.weil_pairing(Q,n)

    print('computing log')
    dd = beta.log(alpha)
    return dd


gx = 479691812266187139164535778017
gy = 568535594075310466177352868412

a = -35
b = 98
p = 1331169830894825846283645180581

E = EllipticCurve(GF(p), [a, b])
A = E.lift_x(1110072782478160369250829345256)
B = E.lift_x(1290982289093010194550717223760)

n_a = mov_attack(a,b,p,gx,gy,1110072782478160369250829345256)
secret = (B*int(n_a)).xy()[0]


# This script combines the Pohlig-Hellman and MOV (Menezes-Okamoto-Vanstone) attacks to solve the elliptic curve discrete logarithm problem (ECDLP).
# The Pohlig-Hellman algorithm is used for smaller subgroups, while the MOV attack exploits pairings to transform the ECDLP into a discrete logarithm problem over finite fields.
# The derived private scalar is then used to compute a shared secret from the given public key, demonstrating cryptographic vulnerabilities in certain elliptic curve setups.
