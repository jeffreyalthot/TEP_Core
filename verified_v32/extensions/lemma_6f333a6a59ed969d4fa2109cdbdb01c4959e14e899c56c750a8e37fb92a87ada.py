from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('p', 'global_smooth_solution', '?v0'), ('false',)), ('imp', ('p', 'global_smooth_solution', '?v0'), ('false',))))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
