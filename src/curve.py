"""
Classes Point et EllipticCurve sur un corps fini F_p.

JALONS 1 et 2 — à compléter.
"""
from typing import Optional

from src.math_utils import mod_inverse


class Point:
    """Point affine (x, y) d'une courbe, ou point à l'infini O (élément neutre)."""

    def __init__(self, x: Optional[int], y: Optional[int], is_infinity: bool = False):
        self.x = None if is_infinity else x
        self.y = None if is_infinity else y
        self.is_infinity = is_infinity

    @classmethod
    def infinity(cls) -> "Point":
        """Construit le point à l'infini O."""
        return cls(None, None, is_infinity=True)

    def __eq__(self, other: object) -> bool:
        # TODO (Jalon 1) : deux points à l'infini sont égaux ;
        # un point à l'infini n'est égal à aucun point affine.
        if (self.__class__ != other.__class__):
            return False
        if ((self.is_infinity and not(other.is_infinity)) or (other.is_infinity and not(self.is_infinity))):
            return False
        if (self.is_infinity and other.is_infinity):
            return True
        return self.y==other.x and self.y==other.y

    def __hash__(self) -> int:
        return hash((self.x, self.y, self.is_infinity))

    def __repr__(self) -> str:
        # TODO (Jalon 1) : affichage lisible, par ex. "Point(3, 6)" ou "Point(O)"
        if (not(self.is_infinity)):
            return f"Point({self.x},{self.y})"
        else :
            return f"Point(0)"


class EllipticCurve:
    """Courbe sous forme courte de Weierstrass : y^2 = x^3 + a*x + b (mod p)."""

    def __init__(self, p: int, a: int, b: int):
        # TODO (Jalon 1) : lever ValueError si la courbe est singulière
        self.p = p
        self.a = a % p
        self.b = b % p

    def is_on_curve(self, pt: Point) -> bool:
        """Vrai si pt appartient à la courbe (O y appartient toujours)."""
        # TODO (Jalon 1)
        raise NotImplementedError

    def neg(self, P: Point) -> Point:
        """Opposé de P."""
        # TODO (Jalon 1)
        raise NotImplementedError

    def add(self, P: Point, Q: Point) -> Point:
        """Loi de groupe P + Q : suivre l'algorithme en 4 étapes du sujet."""
        # TODO (Jalon 1)
        raise NotImplementedError

    def scalar_mult(self, k: int, P: Point) -> Point:
        """Multiplication scalaire k·P par l'algorithme Double-and-Add."""
        # TODO (Jalon 2)
        raise NotImplementedError
