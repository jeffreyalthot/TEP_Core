from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('imp', ('p', 'elliptic_curve_over_Q', '?v0'), ('p', 'rank_equals_order', '?v0')), ('false',)), ('imp', ('imp', ('p', 'elliptic_curve_over_Q', '?v0'), ('p', 'rank_equals_order', '?v0')), ('false',))))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
