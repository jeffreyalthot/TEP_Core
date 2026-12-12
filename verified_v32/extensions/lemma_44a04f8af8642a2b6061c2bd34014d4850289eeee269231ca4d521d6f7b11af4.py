from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'admissible_initial_data', '?x'), ('p', 'global_smooth_solution', '?x'))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'admissible_initial_data', '?x'), ('p', 'global_smooth_solution', '?x'))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
