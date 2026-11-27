"""
Démonstration : recouvrement de la clé privée ECDSA quand un nonce est réutilisé.

JALON 4 — à compléter.

Avant de coder, établissez SUR PAPIER (et sachez refaire au tableau) :
    1. pourquoi deux signatures avec le même nonce k ont le même r ;
    2. l'expression de k en fonction de z1, z2, s1, s2 ;
    3. l'expression de d en fonction de s1, k, z1, r.

Usage : python demo_attack.py
"""


def recover_private_key(m1: bytes, sig1, m2: bytes, sig2) -> int:
    """Retrouve d à partir de deux signatures (r, s1), (r, s2) partageant le même r."""
    # TODO (Jalon 4)
    raise NotImplementedError


def main() -> None:
    # TODO (Jalon 4) : générer une victime, signer deux messages avec le même
    # nonce, retrouver d, puis forger une signature sur un troisième message.
    raise NotImplementedError


if __name__ == "__main__":
    main()
