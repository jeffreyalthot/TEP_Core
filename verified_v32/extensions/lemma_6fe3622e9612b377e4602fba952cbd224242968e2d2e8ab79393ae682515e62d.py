from tep_deduction_verify import check
FORMULA = ('all', '?v0', ('imp', ('imp', ('imp', ('p', 'compact_simple_gauge_group', '?v0'), ('ex', '?q', ('and', ('p', 'quantum_YM_theory', '?v0', '?q'), ('p', 'positive_mass_gap', '?q')))), ('false',)), ('imp', ('imp', ('p', 'compact_simple_gauge_group', '?v0'), ('ex', '?q', ('and', ('p', 'quantum_YM_theory', '?v0', '?q'), ('p', 'positive_mass_gap', '?q')))), ('false',))))
PROOF = ('all_i', '?v1', ('imp_i', ('hyp',)))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
