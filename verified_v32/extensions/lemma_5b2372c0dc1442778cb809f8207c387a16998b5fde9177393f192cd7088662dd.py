from tep_deduction_verify import check
FORMULA = ('all', '?c', ('all', '?v0', ('imp', ('imp', ('p', 'algebraic_cycle_represents', '?c', '?v0'), ('false',)), ('imp', ('p', 'algebraic_cycle_represents', '?c', '?v0'), ('false',)))))
PROOF = ('all_i', '?v1', ('all_i', '?v2', ('imp_i', ('hyp',))))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
