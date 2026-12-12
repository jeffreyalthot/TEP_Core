"""TEP Core — prototype local privé."""
import hashlib, hmac, secrets, time

def double_sha256(x):
    return hashlib.sha256(hashlib.sha256(str(x).encode('ascii')).digest()).digest()

def secondaire(h2, candidat, n):
    if candidat is not None and 0 <= candidat < n and hmac.compare_digest(double_sha256(candidat), h2):
        return candidat
    return None

def candidats(n, limite=100000, mode='hasard', delai=.01):
    if mode not in ('hasard','silence') or n < 1 or limite < 1 or delai < 0:
        raise ValueError('Parametres invalides')
    for k in range(1, limite+1):
        if mode == 'silence':
            time.sleep(delai); candidat=None
        else: candidat=secrets.randbelow(n)
        yield k, candidat

def mecanisme(h2, n, limite=100000, mode='hasard', delai=.01):
    for k, candidat in candidats(n, limite, mode, delai):
        signal=secondaire(h2,candidat,n)
        if signal is not None:
            yield signal

def resoudre(condition, n, limite=100000, mode='hasard', delai=.01):
    """Adaptateur expérimental: remplace uniquement le critère de validation par un prédicat mathématique. None signifie aucune solution trouvée."""
    for k, candidat in candidats(n, limite, mode, delai):
        if candidat is not None and 0 <= candidat < n and condition(candidat):
            return candidat
    return None

__version__ = '1.0.0'

def experience(secret, n, limite=100000, mode='hasard', delai=.01):
    """Reproduit la boucle originale pour une valeur synthétique connue."""
    if not 0 <= secret < n:
        raise ValueError('Secret hors champ')
    h2 = double_sha256(secret)
    debut = time.monotonic()
    exact = False
    autres = 0
    for k, candidat in candidats(n, limite, mode, delai):
        signal = secondaire(h2, candidat, n)
        if signal is not None:
            if signal == secret:
                exact = True
                break
            autres += 1
    return dict(tentatives=k, reponse=signal if exact else None,
                attendue=secret, exact=exact, autres_preimages=autres,
                secondes=time.monotonic()-debut)
