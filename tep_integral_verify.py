"""Check exact certificate and bind it to the intended premises and target."""
from tep_verifier import verify

def verify_bound(cert, binding):
    try:
        return all(cert[k]==binding[k] for k in ('variables','premises','target')) and verify(cert)
    except (KeyError,TypeError):
        return False
