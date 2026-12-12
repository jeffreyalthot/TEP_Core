from tep_autonomous import models, bound_certificate
PROBLEM = 'Yang_Mills'
CERTIFICATE = {'variables': ['a', 'b', 'x', 'y'], 'premises': [[[[1, 0, 0, 0], '1'], [[0, 0, 1, 0], '-1']], [[[0, 1, 0, 0], '1'], [[0, 0, 0, 1], '-1']]], 'target': [[[1, 1, 0, 0], '1'], [[0, 0, 1, 1], '-1']], 'multipliers': [[[[0, 1, 0, 0], '1']], [[[0, 0, 1, 0], '1']]], 'degree': 1}
def verified_consequence():
    if not bound_certificate(CERTIFICATE, *models()[PROBLEM]):
        raise ValueError("Invalid certificate")
    return CERTIFICATE["target"]
