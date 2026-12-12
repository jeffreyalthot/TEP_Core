from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'nontrivial_zeta_zero', '?x'), ('p', 'real_part_one_half', '?x'))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'nontrivial_zeta_zero', '?x'), ('p', 'real_part_one_half', '?x'))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
