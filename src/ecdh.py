"""
Échange de clés ECDH et chiffrement symétrique pédagogique.

JALON 3 — à compléter (encrypt / decrypt sont fournis).
"""
import hashlib
import secrets
from typing import Tuple

from src.curve import Point
from src.secp256k1 import CURVE, G, N


def generate_keypair() -> Tuple[int, Point]:
    """Retourne (d, Q) avec d tiré avec le module secrets dans [1, n-1] et Q = d·G."""
    # TODO (Jalon 3)
    d = 1 + secrets.randbelow(N - 1) 
    Q = CURVE.scalar_mult(d, G)
    return d, Q



def validate_public_key(Q: Point) -> None:
    """Lève ValueError si Q n'est pas une clé publique acceptable. Pourquoi est-ce indispensable ?"""
    # TODO (Jalon 3)
    if (Q is None or Q.is_infinity):
        raise ValueError 
    if not (0 <= Q.x < CURVE.p and 0 <= Q.y < CURVE.p ):
        raise ValueError
    if not CURVE.is_on_curve(Q):
        raise ValueError

def compute_shared_secret(private_key: int, peer_public_key: Point) -> bytes:
    """S = d · Q_pair, puis clé symétrique K = SHA-256(S.x codé sur 32 octets big-endian)."""
    # TODO (Jalon 3)
    validate_public_key(peer_public_key)
    if not (1 <= private_key < N):
        raise ValueError
    
    shared_point = CURVE.scalar_mult(private_key, peer_public_key)
    if shared_point is None or shared_point.is_infinity:
        raise ValueError("Secret partagé invalide")

    shared_x = shared_point.x.to_bytes(32, byteorder="big")
    return hashlib.sha256(shared_x).digest()


# ---------------------------------------------------------------------------
# FOURNI : chiffrement symétrique pédagogique (XOR avec un flux SHA-256).
# Vous devez savoir expliquer ce code en soutenance, pas le réécrire.
# ---------------------------------------------------------------------------

def _keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    """Flux pseudo-aléatoire SHA-256(key || nonce || compteur) — mode compteur."""
    out = bytearray()
    counter = 0
    while len(out) < length:
        out += hashlib.sha256(key + nonce + counter.to_bytes(8, "big")).digest()
        counter += 1
    return bytes(out[:length])


def encrypt(key: bytes, plaintext: bytes) -> bytes:
    """Format : nonce (16 octets) || chiffré. Non authentifié : usage pédagogique uniquement."""
    nonce = secrets.token_bytes(16)
    ks = _keystream(key, nonce, len(plaintext))
    return nonce + bytes(a ^ b for a, b in zip(plaintext, ks))


def decrypt(key: bytes, ciphertext: bytes) -> bytes:
    """Opération inverse de encrypt."""
    nonce, body = ciphertext[:16], ciphertext[16:]
    ks = _keystream(key, nonce, len(body))
    return bytes(a ^ b for a, b in zip(body, ks))
