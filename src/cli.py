"""
Interface en ligne de commande.

JALON 4 — à compléter. Commandes attendues (depuis la racine du projet) :
    python -m src.cli keygen   --out alice
        -> écrit alice.priv.json et alice.pub.json (format : voir src/keyio.py)
    python -m src.cli sign     --key alice.priv.json --file doc.pdf --out doc.sig.json
    python -m src.cli verify   --pub alice.pub.json  --file doc.pdf --sig doc.sig.json
        -> code de retour 0 si valide, 1 si invalide
    python -m src.cli exchange --message "Bonjour Bob"
        -> simule Alice/Bob : ECDH, dérivation de clé, chiffrement puis déchiffrement

Conseil : module argparse, sous-commandes (add_subparsers).
"""
import sys


def main(argv=None) -> int:
    # TODO (Jalon 4)
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main())
