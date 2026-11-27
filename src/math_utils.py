"""
Arithmétique modulaire : algorithme d'Euclide étendu et inverse modulaire.

JALON 1 — à compléter.
"""
from typing import Tuple
import math

def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """
    TODO : Algorithme d'Euclide étendu.
    Retourne (g, u, v) tels que a*u + b*v = g = pgcd(a, b).

    Exemple : extended_gcd(240, 46) -> (2, -9, 47) car 240*(-9) + 46*47 = 2.
    """

    g = 0
    u = 0
    v = 1
    res = a
    reste = b
    nv_reste = 1

    while reste != 0:
        quotient = res // reste
        nv_reste = res - reste * quotient
        res = reste
        reste = nv_reste

    g = res
    if (g < 0):
        g = -g
        u = -u
        v = -v
    
    raise NotImplementedError


def mod_inverse(a: int, m: int) -> int:
    """
    Inverse de a modulo m : l'unique u de [1, m-1] tel que a*u ≡ 1 (mod m).

    Doit lever ValueError si a n'est pas inversible modulo m.
    Exemple : mod_inverse(12, 97) -> 89.
    """
    # TODO (Jalon 1) : utiliser extended_gcd
    raise NotImplementedError
