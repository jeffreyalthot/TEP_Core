from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'closed_simply_connected_3_manifold', '?x'), ('p', 'homeomorphic_S3', '?x'))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'closed_simply_connected_3_manifold', '?x'), ('p', 'homeomorphic_S3', '?x'))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
