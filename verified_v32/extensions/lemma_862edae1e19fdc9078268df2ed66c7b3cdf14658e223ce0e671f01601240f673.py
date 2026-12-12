from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'rational_Hodge_class', '?x'), ('ex', '?c', ('p', 'algebraic_cycle_represents', '?c', '?x')))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'rational_Hodge_class', '?x'), ('ex', '?c', ('p', 'algebraic_cycle_represents', '?c', '?x')))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
