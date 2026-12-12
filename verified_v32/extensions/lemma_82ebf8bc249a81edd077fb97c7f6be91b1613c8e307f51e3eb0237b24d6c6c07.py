from tep_deduction_verify import check
FORMULA = ('all', '?q', ('all', '?v0', ('imp', ('imp', ('and', ('p', 'quantum_YM_theory', '?v0', ('S', '?q')), ('p', 'positive_mass_gap', ('S', '?q'))), ('false',)), ('imp', ('and', ('p', 'quantum_YM_theory', '?v0', ('S', '?q')), ('p', 'positive_mass_gap', ('S', '?q'))), ('false',)))))
PROOF = ('all_i', '?v1', ('all_i', '?v2', ('imp_i', ('hyp',))))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
