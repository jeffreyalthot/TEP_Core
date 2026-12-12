import sympy as s

def cases():
    x,y,z,w,a,b=s.symbols('x y z w a b')
    return [
      ('Riemann',(x,y),[x+y-1,x-y],2*x-1,'Exclude all off-critical-line zeros; symmetry alone does not imply x=y.'),
      ('P vs NP',(x,y),[x*x-x,y*y-y,x+y-1],x*y,'Prove P=NP or P!=NP; this is a local Boolean constraint.'),
      ('Navier-Stokes',(x,y,a,b),[a-y,b+x],a*a+b*b-x*x-y*y,'Global smoothness/existence or admissible breakdown in 3D.'),
      ('Yang-Mills',(a,b,x,y),[a-x,b-y],a*b-x*y,'Construct nontrivial quantum Yang-Mills in 4D and positive mass gap.'),
      ('BSD',(x,y),[y*y-x**3+x],y*y-x*(x-1)*(x+1),'Rank equals order of vanishing of L-function at 1.'),
      ('Hodge',(a,b,x,y),[a-x,b-y],a+b-x-y,'All rational Hodge classes are rational algebraic cycle classes.'),
      ('Poincare',(x,y,z,w),[x*x+y*y+z*z+w*w-1],1-x*x-y*y-z*z-w*w,'Formalize Perelman proof for every closed simply connected 3-manifold.')]
