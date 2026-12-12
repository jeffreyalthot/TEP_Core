from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('p', 'closed_simply_connected_3_manifold', '?v0'), ('p', 'closed_simply_connected_3_manifold', '?v0')))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
