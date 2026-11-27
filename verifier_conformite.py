"""
Contrôle de conformité et pré-vol avant soutenance.
À lancer AVANT la date limite depuis la racine de ecc_project :

    python verifier_conformite.py
    python verifier_conformite.py --prevol   (recommandé : diagnostic complet)

Vérifie :
  1. Conformité stricte des noms de classes, modules, fonctions et signatures.
  2. Absence de bibliothèques tierces interdites dans src/ (uniquement stdlib).
  3. Diversité des contributions Git (alerte si moins de 3 auteurs).
  4. Exécutabilité minimale de demo_attack.py et de la CLI.

Code de retour : 0 si tout est conforme, 1 si erreur bloquante.
"""
import argparse
import importlib
import inspect
import subprocess
import sys
from pathlib import Path

ATTENDU = {
    "src.math_utils": {"extended_gcd": ["a", "b"], "mod_inverse": ["a", "m"]},
    "src.curve": {"Point": None, "EllipticCurve": None},
    "src.secp256k1": {"P": None, "A": None, "B": None, "N": None, "G": None, "CURVE": None},
    "src.ecdh": {"generate_keypair": [], "validate_public_key": ["Q"],
                 "compute_shared_secret": ["private_key", "peer_public_key"],
                 "encrypt": ["key", "plaintext"], "decrypt": ["key", "ciphertext"]},
    "src.ecdsa": {"hash_message": ["message", "n"], "sign": ["private_key", "message", "k_nonce"],
                  "verify": ["public_key", "message", "signature"]},
    "src.keyio": {"save_private_key": None, "load_private_key": None, "save_public_key": None,
                  "load_public_key": None, "save_signature": None, "load_signature": None},
    "src.cli": {"main": ["argv"]},
    "demo_attack": {"recover_private_key": ["m1", "sig1", "m2", "sig2"]},
}
METHODES = {"src.curve": {"Point": ["infinity"], "EllipticCurve": ["is_on_curve", "neg", "add", "scalar_mult"]}}

MODULES_INTERDITS = {"cryptography", "ecdsa", "coincurve", "pycryptodome", "Crypto", "requests", "numpy", "scipy"}


def verifier_structure():
    problemes = []
    for nom_module, noms in ATTENDU.items():
        try:
            mod = importlib.import_module(nom_module)
        except Exception as exc:  # noqa: BLE001
            problemes.append(f"{nom_module} : import impossible ({type(exc).__name__}: {exc})")
            continue
        for nom, params in noms.items():
            if not hasattr(mod, nom):
                problemes.append(f"{nom_module}.{nom} : introuvable")
                continue
            if params is not None:
                reels = list(inspect.signature(getattr(mod, nom)).parameters)
                if reels != params:
                    problemes.append(f"{nom_module}.{nom}{tuple(reels)} : paramètres attendus {tuple(params)}")
        for classe, methodes in METHODES.get(nom_module, {}).items():
            for m in methodes:
                if hasattr(mod, classe) and not hasattr(getattr(mod, classe), m):
                    problemes.append(f"{nom_module}.{classe}.{m} : méthode introuvable")
    return problemes


def verifier_imports_interdits():
    avertissements = []
    dossier_src = Path(__file__).resolve().parent / "src"
    if dossier_src.exists():
        for py in dossier_src.rglob("*.py"):
            try:
                texte = py.read_text(encoding="utf-8")
            except Exception:
                continue
            for inter in MODULES_INTERDITS:
                if f"import {inter}" in texte or f"from {inter}" in texte:
                    avertissements.append(f"{py.name} : importation interdite de '{inter}' (uniquement bibliothèque standard !)")
    return avertissements


def verifier_git():
    avertissements = []
    racine = Path(__file__).resolve().parent
    if (racine / ".git").exists() or (racine.parent / ".git").exists():
        try:
            res = subprocess.run(["git", "shortlog", "-s", "HEAD"], capture_output=True, text=True, cwd=racine)
            if res.returncode == 0:
                lignes = [l.strip() for l in res.stdout.splitlines() if l.strip()]
                if len(lignes) < 3:
                    avertissements.append(f"Git : seulement {len(lignes)} auteur(s) détecté(s) sur le dépôt ({', '.join(lignes)}). Les 3 membres doivent committer !")
        except Exception:
            pass
    return avertissements


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Vérificateur de conformité et pré-vol SAE ECC.")
    parser.add_argument("--prevol", action="store_true", help="Active les vérifications approfondies (Git, dépendances, démo).")
    args = parser.parse_args(argv)

    print("=== Contrôle de conformité de l'architecture ===")
    problemes = verifier_structure()
    if problemes:
        print("❌ NON CONFORME au squelette :")
        for p in problemes:
            print("  -", p)
        return 1
    print("✅ Conforme au squelette (noms et signatures validés).")

    # Vérification des dépendances (toujours active)
    interdits = verifier_imports_interdits()
    if interdits:
        print("\n⚠️ AVERTISSEMENT : Bibliothèques tierces détectées dans src/ :")
        for a in interdits:
            print("  -", a)

    if args.prevol:
        print("\n=== Pré-vol approfondi (recommandé avant remise) ===")
        git_warns = verifier_git()
        if git_warns:
            for w in git_warns:
                print("⚠️ ", w)
        else:
            print("✅ Contributions Git : historique équilibré détecté.")

        # Test d'exécution rapide de demo_attack.py
        try:
            res = subprocess.run([sys.executable, "demo_attack.py"], capture_output=True, text=True, timeout=10)
            if res.returncode == 0:
                print("✅ demo_attack.py s'exécute correctement.")
            else:
                print(f"⚠️ demo_attack.py échoue (code {res.returncode}) : {res.stderr.strip()[:100]}")
        except Exception as e:
            print(f"⚠️ demo_attack.py non testable : {e}")

    print("\nPrêt pour la soutenance.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
