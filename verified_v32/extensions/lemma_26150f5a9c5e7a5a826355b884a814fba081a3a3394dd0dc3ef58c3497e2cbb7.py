from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('p', 'algebraic_cycle_represents', '0', '?v0'), ('false',)), ('imp', ('p', 'algebraic_cycle_represents', '0', '?v0'), ('false',))))
PROOF = ('raa', ('imp_e', ('all', '?v0', ('imp', ('imp', ('p', 'algebraic_cycle_represents', '0', '?v0'), ('false',)), ('imp', ('p', 'algebraic_cycle_represents', '0', '?v0'), ('false',)))), ('hyp',), ('all_i', '?v1', ('imp_i', ('hyp',)))))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
