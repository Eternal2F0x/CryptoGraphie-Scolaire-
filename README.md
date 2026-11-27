# SAE — Cryptographie sur courbes elliptiques (BUT 2)

> **À lire en premier.** Seule la **soutenance** valide la SAE. Le code de ce dépôt
> n'est pas noté en tant que tel : c'est votre **préparation** pour la soutenance.
> Le jour J, chaque membre du trinôme devra, **seul et sans notes**, expliquer
> n'importe quelle ligne de ce dépôt, la modifier en direct et corriger un bug
> introduit par le jury. Un code parfait que vous ne savez pas expliquer ne vaut rien.

## Installation

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Python 3.10 ou plus. Aucune bibliothèque cryptographique externe n'est autorisée
(seuls `hashlib`, `secrets`, `argparse`, `json` de la bibliothèque standard).

## Contenu

| Fichier | Statut | Jalon |
|---|---|---|
| `src/math_utils.py` | à compléter | 1 |
| `src/curve.py` | à compléter | 1 et 2 |
| `src/secp256k1.py` | fourni | 2 |
| `src/ecdh.py` | à compléter (`encrypt`/`decrypt` fournis) | 3 |
| `src/ecdsa.py` | à compléter (`hash_message` fourni) | 3 |
| `src/keyio.py` | fourni (format JSON imposé) | 4 |
| `verifier_conformite.py` | fourni : à lancer avant la date limite | — |
| `.gitignore` | fourni (ne versionnez pas `.venv`, `__pycache__`) | — |
| `src/cli.py` | à écrire | 4 |
| `demo_attack.py` | à écrire | 4 |
| `tests/test_ecc.py` | jalons 1-2 fournis, jalons 3-4 à écrire | 1 à 4 |

## Commandes utiles

```bash
python -m pytest -v                      # points de contrôle
python verifier_conformite.py            # noms de fichiers/fonctions conformes au squelette ?
python demo_attack.py                    # attaque du nonce répété
python -m src.cli keygen --out alice
python -m src.cli sign --key alice.priv.json --file doc.pdf --out doc.sig.json
python -m src.cli verify --pub alice.pub.json --file doc.pdf --sig doc.sig.json
python -m src.cli exchange --message "Bonjour Bob"
```

## À compléter par le trinôme

- Répartition du travail (qui a fait quoi — **chacun doit pourtant tout maîtriser**) :
- Résultats obtenus / captures :
- Extensions réalisées (facultatif) :
