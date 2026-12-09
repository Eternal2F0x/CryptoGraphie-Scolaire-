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
            return False        # Par défaut : si les objets ne sont pas de la même classe : retourner faux
        if ((self.is_infinity and not(other.is_infinity)) or (other.is_infinity and not(self.is_infinity))):
            return False        # Si l'un des points est infini mais pas l'autre, retourner faux
        if (self.is_infinity and other.is_infinity):
            return True         # S'ils sont tout les deux infini, retourner vrai
        return self.x==other.x and self.y==other.y      # Si aucun n'est infini, retourner l'égalité de leur coordonnées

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
        discriminant = (4* (a ** 3) + 27 * (b ** 2)) % p
        if discriminant ==0:
            raise ValueError("La courbe est singulière, car le discriminant est nul modulo p.")
        self.p = p
        self.a = a % p
        self.b = b % p

    def is_on_curve(self, pt: Point) -> bool:
        """Vrai si pt appartient à la courbe (O y appartient toujours)."""
        # TODO (Jalon 1)
        if (pt.is_infinity):
            return True     # Si le point est infini, il est TOUJOURS sur la courbe
        return (pt.y**2)%self.p==(pt.x**3 + self.a*pt.x + self.b)%self.p # Formule de calcule pour savoir si le point est sur la courbe.

    def neg(self, P: Point) -> Point:
        """Opposé de P."""
        # TODO (Jalon 1)
        return Point.__init__(self,P.x, -(P.y), False)       # retourner l'opposé du point (même X mais Y opposé)

    def add(self, P: Point, Q: Point) -> Point:
        """Loi de groupe P + Q : suivre l'algorithme en 4 étapes du sujet."""
        # TODO (Jalon 1)
        if (Q==None or P==None):
            return Point.infinity()     # on vérifie que les deux paramètres sont des points
        # Etape 1
        if (Q.is_infinity):
            return P            # Si l'un des Points est infini, on retourne l'autre
        if (P.is_infinity):
            return Q
        # Etape 2
        if (P.x == Q.x and ((P.y+Q.y)%self.p)==0):
            return Point.infinity()         # Si les points sont opposés, on retourne l'élément neutre
        # Etape 3
        pq = P.__eq__(Q)            # On verifie si les points sont les mêmes, ça servira pour la suite
        if (not(pq)):
            # Cas P != Q
            lbda = ((Q.y-P.y)*mod_inverse(Q.x-P.x, self.p))%self.p  # Calcul de lambda selon notre cas
            doublageP = False       # Utilisation du doublage P ou non
        else :
            # Cas P = Q
            if P.y==0:
                return Point.infinity()  # Si la tangente est verticale, on retourne l'élément neutre
            else :
                lbda = (((3*P.x**2)+self.a)*mod_inverse(2*P.y, self.p))%self.p  # Calcul de lambda selon notre cas
                doublageP = True    # Utilisation du doublage P ou non
        # Etape 4
        if (doublageP):         # Si le doublage P a été utilisé :
            x3 = ((lbda**2)-2*P.x)%self.p         # formule de calcule de x3 si le doublage est actif
        else:
            x3 = (lbda**2-P.x-Q.x)%self.p       # formule de calcule de x3 si le doublage n'est pas utilisé
        y3 = (lbda*(P.x-x3)-P.y)%self.p         # formule de calcule de y3
        return Point(x3, y3)    # Creation du point

        

    def scalar_mult(self, k: int, P: Point) -> Point:
        """Multiplication scalaire k·P par l'algorithme Double-and-Add."""
        # TODO (jalon 2)
        if k == 0 or P.is_infinity:
            return Point.infinity()
        result = Point.infinity()
        current = P 
        while k > 0:
            if k & 1:
                result = self.add(result, current)
            current = self.add(current, current)
            k >>= 1
        return result
