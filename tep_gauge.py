"""Classical polynomial matrix connections: curvature and Bianchi identity (not QFT)."""
import sympy as s

def comm(a,b):return a*b-b*a

def curvature(A,x):
    if len(A)!=len(x) or not A or any(a.shape!=A[0].shape for a in A) or A[0].rows!=A[0].cols:raise ValueError('connection')
    return {(i,j):(A[j].diff(x[i])-A[i].diff(x[j])+comm(A[i],A[j])).applyfunc(s.expand) for i in range(len(x)) for j in range(len(x))}
def bianchi(A,x):
    F=curvature(A,x);out={}
    for i in range(len(x)):
        for j in range(i+1,len(x)):
            for k in range(j+1,len(x)):
                out[i,j,k]=(F[j,k].diff(x[i])+comm(A[i],F[j,k])+F[k,i].diff(x[j])+comm(A[j],F[k,i])+F[i,j].diff(x[k])+comm(A[k],F[i,j])).applyfunc(s.expand)
    return out

def demo():
    x,y,z=s.symbols('x y z');A=[s.Matrix([[0,x*y],[0,0]]),s.Matrix([[0,0],[y*z,0]]),s.diag(z*x,-z*x)];F=curvature(A,(x,y,z));B=bianchi(A,(x,y,z))
    return {'scope':'classical polynomial sl2 connection, not quantum Yang-Mills','curvature':{str(k):str(v) for k,v in F.items() if k[0]<k[1]},'bianchi':{str(k):str(v) for k,v in B.items()},'identity_verified':all(v==s.zeros(2) for v in B.values()),'global_status':'NOT_PROVED_BY_TEP'}
