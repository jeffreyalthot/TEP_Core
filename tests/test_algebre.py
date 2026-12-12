import unittest
from unittest.mock import patch
from solveur_algebrique import calculer
class TestAlgebre(unittest.TestCase):
    def test_lineaire(self): self.assertEqual(calculer(['2*x+15=125'])['resultat'],'{55}')
    def test_quadratique(self): self.assertEqual(calculer(['x^2-9=0'])['resultat'],'{-3, 3}')
    def test_complexe(self): self.assertEqual(calculer(['x^2+1=0'],domaine='complex')['resultat'],'{-I, I}')
    def test_pole(self): self.assertEqual(calculer(['(x^2-1)/(x-1)=2'])['resultat'],'EmptySet')
    def test_systeme(self): self.assertEqual(calculer(['x+y=5','x-y=1'],('x','y'))['resultat'],'{(3, 2)}')
    def test_exhaustif(self): self.assertEqual(calculer(['x^2=4'],mode='exhaustive',borne=3)['resultat'],'[(-2,), (2,)]')
    def test_tep(self):
        with patch('tep_core.secrets.randbelow',return_value=5):
            self.assertEqual(calculer(['x=2'],mode='tep',borne=3)['statut'],'SOLUTION_VERIFIEE')
    def test_limite(self): self.assertEqual(calculer(['x=2'],mode='exhaustive',borne=3,limite=1)['statut'],'RECHERCHE_PARTIELLE')
    def test_factor(self): self.assertEqual(calculer(['x^2-9'],mode='factor')['resultat'],'(x - 3)*(x + 3)')
    def test_derivee(self): self.assertEqual(calculer(['x^3'],mode='differentiate')['resultat'],'3*x**2')
    def test_integrale(self): self.assertEqual(calculer(['2*x'],mode='integrate')['resultat'],'x**2')
    def test_refus(self):
        with self.assertRaises(ValueError): calculer(['__import__("os")'])
