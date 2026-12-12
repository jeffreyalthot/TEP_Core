from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('imp', ('p', 'closed_simply_connected_3_manifold', '?v0'), ('p', 'homeomorphic_S3', '?v0')), ('false',)), ('imp', ('imp', ('p', 'closed_simply_connected_3_manifold', '?v0'), ('p', 'homeomorphic_S3', '?v0')), ('false',))))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
