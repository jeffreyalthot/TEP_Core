"""Exact checker for the analytic eta-integral bound documented in README_ZERO_BAND.md."""
from fractions import Fraction as Q

def verify(c):
    try:
        if set(c) != {'rule','height','margin','scope'}: return False
        if c['rule'] != 'eta_cosine_symmetry_v1' or c['scope'] != '0<Re(s)<1': return False
        if type(c['height']) is not str or type(c['margin']) is not str: return False
        h=Q(c['height'])
        margin=Q(1,8)-h*h
        return h>=0 and margin>0 and Q(c['margin'])==margin
    except (ValueError, TypeError, ZeroDivisionError, KeyError): return False
