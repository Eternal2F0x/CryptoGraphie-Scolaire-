"""
Signature et vérification ECDSA sur secp256k1.

JALON 3 — à compléter.
Attention : d, k, z, r, s, u1, u2 se calculent modulo n, pas modulo p !
"""
import hashlib
import secrets
from typing import Optional, Tuple

from src.curve import Point
from src.math_utils import mod_inverse
from src.secp256k1 import CURVE, G, N

Signature = Tuple[int, int]


def hash_message(message: bytes, n: int = N) -> int:
    """FOURNI : condensat SHA-256 interprété en entier big-endian puis réduit mod n."""
    digest = hashlib.sha256(message).digest()
    return int.from_bytes(digest, byteorder="big") % n


def sign(private_key: int, message: bytes, k_nonce: Optional[int] = None) -> Signature:
    """
    Signe un message et retourne (r, s).

    k_nonce permet d'imposer le nonce : réservé à la démonstration d'attaque.
    Sinon, k est tiré avec le module secrets. Recommencer si r = 0 ou s = 0.
    """
    # TODO (Jalon 3)
    z = hash_message(message)
    if k_nonce==None:
        k = secrets.randbelow(N-1)+1
        ephemere = Point(G.x*k, G.y*k)
        r = ephemere.x%N
        s = (k**-1)*(z + r * private_key)%N
        while r==0 or s==0:
            k = secrets.randbelow(N-1)+1
            ephemere = Point(G.x*k, G.y*k)
            r = ephemere.x%N
            s = (k**-1)*(z + r * private_key)%N
        return (r,s)
    else:
        ephemere = Point(G.x*k, G.y*k)
        r = ephemere.x%N
        s = (k**-1)*(z + r * private_key)%N
        return (r,s)
        

        



def verify(public_key: Point, message: bytes, signature: Signature) -> bool:
    """Vrai si et seulement si signature est valide. Ne doit jamais lever d'exception."""
    # TODO (Jalon 3)
    raise NotImplementedError
