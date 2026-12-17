"""
Tests fournis = POINTS DE CONTRÔLE des jalons 1 et 2. Lancement : python -m pytest -v

Ces tests ne valident pas la SAE : ils vous disent seulement si vous êtes prêts
pour la suite. À vous d'écrire les tests des jalons 3 et 4 (classes à compléter
en bas du fichier) : on vous demandera en soutenance de les expliquer et d'en
ajouter un en direct.
"""
import unittest

from src.curve import EllipticCurve, Point
from src.math_utils import extended_gcd, mod_inverse
from src.ecdh import *

TOY = EllipticCurve(p=97, a=2, b=3)
P_TOY = Point(3, 6)  # attention : d'ordre 5 seulement (5P = O)
G_TOY = Point(0, 10)  # d'ordre 50 : meilleur point pour tester scalar_mult
O = Point.infinity()


class TestJalon1(unittest.TestCase):
    def test_extended_gcd_bezout(self):
        for a, b in [(240, 46), (17, 97), (12, 97), (0, 5)]:
            g, u, v = extended_gcd(a, b)
            self.assertEqual(a * u + b * v, g)

    def test_mod_inverse(self):
        self.assertEqual(mod_inverse(3, 11), 4)
        self.assertEqual(mod_inverse(12, 97), 89)
        with self.assertRaises(ValueError):
            mod_inverse(0, 97)

    def test_point_on_curve(self):
        self.assertTrue(TOY.is_on_curve(P_TOY))
        self.assertFalse(TOY.is_on_curve(Point(3, 7)))

    def test_doubling_value(self):
        # Exemple du sujet : 2P = (80, 10)
        self.assertEqual(TOY.add(P_TOY, P_TOY), Point(80, 10))

    def test_neutral_and_opposite(self):
        self.assertEqual(TOY.add(P_TOY, O), P_TOY)
        self.assertEqual(TOY.add(O, P_TOY), P_TOY)
        self.assertEqual(TOY.add(P_TOY, TOY.neg(P_TOY)), O)


class TestJalon2(unittest.TestCase):
    def test_scalar_mult_matches_naive(self):
        # G_TOY est d'ordre 50 : k < 120 parcourt plus de deux cycles complets.
        acc = O
        for k in range(0, 120):
            self.assertEqual(TOY.scalar_mult(k, G_TOY), acc, f"k = {k}")
            acc = TOY.add(acc, G_TOY)

    def test_toy_point_orders(self):
        self.assertEqual(TOY.scalar_mult(5, P_TOY), O)
        self.assertEqual(TOY.scalar_mult(50, G_TOY), O)
        self.assertNotEqual(TOY.scalar_mult(25, G_TOY), O)

    def test_order_of_generator(self):
        from src.secp256k1 import CURVE, G, N

        self.assertTrue(CURVE.is_on_curve(G))
        self.assertEqual(CURVE.scalar_mult(N, G), O)


class TestJalon3(unittest.TestCase):
    def test_ECDH_keypair(self):
        d, Q = generate_keypair()
        self.assertTrue(1 <= d < N)
        self.assertEqual(CURVE.scalar_mult(d, G), Q)
        self.assertTrue(CURVE.is_on_curve(Q))

    def test_ECDH_publicKey_verify(self):
        Xneg = Point(-1, G.y)
        Yneg = Point(G.x, -1)
        Xsup = Point(CURVE.p, G.y)
        Ysup = Point(G.x, CURVE.p)
        OutCurve = Point(G.x, G.y+1)

        vals_error = [O, None, Xneg, Yneg, Xsup, Ysup, OutCurve]

        for val in vals_error:
            with self.assertRaises(ValueError):
                validate_public_key(val)

    def test_ECDH_shared_key(self):
        a1, a2 = generate_keypair()
        b1, b2 = generate_keypair()
        k_a = compute_shared_secret(a1, b2)
        k_b = compute_shared_secret(b1, a2)
        self.assertEqual(k_a, k_b)

    def test_EDCSA_verify(self):
        from src.ecdsa import CURVE, G, N, hash_message, sign, verify
    
        d = 123456789
        Q = CURVE.scalar_mult(d, G)
        msg = "message de test"
        k = 987654321
        R = CURVE.scalar_mult(k, G)
        r = R.x % N
        z = hash_message(msg, N)
        s = (mod_inverse(k, N) * (z + r * d)) % N
            
        self.assertTrue(verify(Q, msg, (r, s)))
    

class TestJalon4(unittest.TestCase):
    # TODO : l'attaque retrouve bien d ; la CLI signe et vérifie un fichier.
    pass


if __name__ == "__main__":
    unittest.main()
