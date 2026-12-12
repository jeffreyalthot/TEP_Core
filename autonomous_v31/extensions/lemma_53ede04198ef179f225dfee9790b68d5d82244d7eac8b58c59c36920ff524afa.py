from tep_autonomous import models, bound_certificate
PROBLEM = 'Poincare'
CERTIFICATE = {'variables': ['x', 'y', 'z', 'w'], 'premises': [[[[2, 0, 0, 0], '1'], [[0, 2, 0, 0], '1'], [[0, 0, 2, 0], '1'], [[0, 0, 0, 2], '1'], [[0, 0, 0, 0], '-1']]], 'target': [[[2, 0, 0, 0], '1'], [[0, 2, 0, 0], '1'], [[0, 0, 2, 0], '1'], [[0, 0, 0, 2], '1'], [[0, 0, 0, 0], '-1']], 'multipliers': [[[[0, 0, 0, 0], '1']]], 'degree': 0}
def verified_consequence():
    if not bound_certificate(CERTIFICATE, *models()[PROBLEM]):
        raise ValueError("Invalid certificate")
    return CERTIFICATE["target"]
