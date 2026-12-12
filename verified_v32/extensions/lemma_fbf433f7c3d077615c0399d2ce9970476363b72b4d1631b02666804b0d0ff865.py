from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('imp', ('p', 'rational_Hodge_class', '?v0'), ('ex', '?c', ('p', 'algebraic_cycle_represents', '?c', '?v0'))), ('false',)), ('imp', ('imp', ('p', 'rational_Hodge_class', '?v0'), ('ex', '?c', ('p', 'algebraic_cycle_represents', '?c', '?v0'))), ('false',))))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
