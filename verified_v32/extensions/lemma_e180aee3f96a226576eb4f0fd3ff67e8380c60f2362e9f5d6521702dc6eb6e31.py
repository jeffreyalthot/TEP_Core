from tep_deduction_verify import check
FORMULA = ('imp', ('imp', ('all', '?x', ('imp', ('p', 'compact_simple_gauge_group', '?x'), ('ex', '?q', ('and', ('p', 'quantum_YM_theory', '?x', '?q'), ('p', 'positive_mass_gap', '?q'))))), ('false',)), ('imp', ('all', '?x', ('imp', ('p', 'compact_simple_gauge_group', '?x'), ('ex', '?q', ('and', ('p', 'quantum_YM_theory', '?x', '?q'), ('p', 'positive_mass_gap', '?q'))))), ('false',)))
PROOF = ('imp_i', ('hyp',))
def verified():
    if not check((), FORMULA, PROOF):
        raise ValueError("invalid proof")
    return FORMULA
