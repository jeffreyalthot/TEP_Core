from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('p', 'P_equals_NP'), ('false',)), ('imp', ('p', 'P_equals_NP'), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
