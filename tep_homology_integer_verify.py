"""Replay integer matrix and group certificates; no Smith algorithm invoked."""
from itertools import combinations
from sympy import Matrix, zeros


def verify(c):
    try:
        faces=set()
        for f in c['facets']:
            if not f or any(type(x)!=int for x in f) or len(set(f))!=len(f): return False
            for n in range(1,len(f)+1): faces.update(combinations(sorted(f),n))
        levels=[sorted(x for x in faces if len(x)==k) for k in range(1,max(map(len,faces))+1)]
        if len(c['smith'])!=len(levels)-1:return False
        ranks=[0]; torsion=[]; previous=None
        for k,s in enumerate(c['smith'],1):
            lo,hi=levels[k-1:k+1]; m=zeros(len(lo),len(hi))
            for j,f in enumerate(hi):
                for i in range(len(f)):m[lo.index(f[:i]+f[i+1:]),j]=(-1)**i
            if previous is not None and previous*m!=zeros(previous.rows,m.cols):return False
            previous=m
            if any(type(x)!=int for row in s['left']+s['right'] for x in row):return False
            u,v=Matrix(s['left']),Matrix(s['right']); diag=s['diagonal']
            if u.shape!=(m.rows,m.rows) or v.shape!=(m.cols,m.cols):return False
            if abs(u.det())!=1 or abs(v.det())!=1:return False
            if len(diag)!=min(m.shape) or any(type(x)!=int or x<0 for x in diag):return False
            for a,b in zip(diag,diag[1:]):
                if (a==0 and b!=0) or (a!=0 and b%a!=0):return False
            d=zeros(*m.shape)
            for i,x in enumerate(diag):d[i,i]=x
            if u*m*v!=d:return False
            ranks.append(sum(x!=0 for x in diag));torsion.append([x for x in diag if x>1])
        ranks.append(0);torsion.append([])
        if c['homology']!=[dict(free=len(l)-ranks[i]-ranks[i+1],torsion=torsion[i]) for i,l in enumerate(levels)]:return False
        p=c['presentation']; vertices={v[0] for v in levels[0]}; edges=set(levels[1] if len(levels)>1 else [])
        tree=[tuple(e) for e in p['tree']]; other=[tuple(e) for e in p['generators']]
        if len(tree)+len(other)!=len(edges) or set(tree+other)!=edges:return False
        parts=[{v} for v in vertices]
        for a,b in tree:
            x=next(s for s in parts if a in s);y=next(s for s in parts if b in s)
            if x is y:return False
            parts.remove(x);parts.remove(y);parts.append(x|y)
        if any(not any(a in s and b in s for s in parts) for a,b in edges):return False
        connected=len(parts)==1
        if p['connected'] is not connected:return False
        def reduce_word(w):
            w=list(w);i=0
            while i<len(w)-1:
                if w[i]==-w[i+1]:del w[i:i+2];i=max(0,i-1)
                else:i+=1
            return w
        words=[]
        for a,b,d in levels[2] if len(levels)>2 else []:
            words.append(reduce_word([sgn*(other.index(e)+1) for e,sgn in [((a,b),1),((b,d),1),((a,d),-1)] if e in other]))
        if words!=p['relators']:return False
        remaining=set(range(1,len(other)+1));g=c['group']
        for x in g['eliminated']:
            if type(x)!=int or x not in remaining or not any(w==[x] or w==[-x] for w in words):return False
            remaining.remove(x);words=[reduce_word([v for v in w if abs(v)!=x]) for w in words]
        return g['remaining']==sorted(remaining) and g['status']==('TRIVIAL_CERTIFIED' if connected and not remaining else 'UNKNOWN')
    except (KeyError,ValueError,TypeError,IndexError,ArithmeticError,AttributeError):return False
