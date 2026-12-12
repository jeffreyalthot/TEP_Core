from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'elliptic_curve_over_Q', '?x'), ('p', 'rank_equals_order', '?x'))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'elliptic_curve_over_Q', '?x'), ('p', 'rank_equals_order', '?x'))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
