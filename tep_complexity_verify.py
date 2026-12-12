"""Independent checker for the all-zero transcript adversary for OR."""
def verify(cert):
    if not isinstance(cert,dict) or set(cert)!={'n','queries','alternative','scope'}: return False
    n=cert['n']; q=cert['queries']; a=cert['alternative']
    if type(n) is not int or not 1<=n<=100000 or not isinstance(q,list) or len(q)>=n: return False
    if any(type(i) is not int or not 0<=i<n for i in q): return False
    return type(a) is int and 0<=a<n and a not in q and cert['scope']=='deterministic_bit_query_OR'
