"""
Sérialisation des clés et signatures au format JSON (entiers en hexadécimal).

Format imposé par le sujet :
    clé privée : {"type": "ecc-private", "curve": "secp256k1", "d": "0x…"}
    clé publique : {"type": "ecc-public",  "curve": "secp256k1", "x": "0x…", "y": "0x…"}
    signature : {"type": "ecdsa-signature", "curve": "secp256k1", "r": "0x…", "s": "0x…"}

Fichier FOURNI : format de fichiers imposé, à ne pas modifier.
"""
import json
from pathlib import Path
from typing import Tuple

from src.curve import Point

CURVE_NAME = "secp256k1"


def _write(path: str, obj: dict) -> None:
    Path(path).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def _read(path: str, expected_type: str) -> dict:
    obj = json.loads(Path(path).read_text(encoding="utf-8"))
    if obj.get("type") != expected_type or obj.get("curve") != CURVE_NAME:
        raise ValueError(f"{path} n'est pas un fichier '{expected_type}' pour {CURVE_NAME}.")
    return obj


def save_private_key(path: str, d: int) -> None:
    _write(path, {"type": "ecc-private", "curve": CURVE_NAME, "d": hex(d)})


def load_private_key(path: str) -> int:
    return int(_read(path, "ecc-private")["d"], 16)


def save_public_key(path: str, Q: Point) -> None:
    _write(path, {"type": "ecc-public", "curve": CURVE_NAME, "x": hex(Q.x), "y": hex(Q.y)})


def load_public_key(path: str) -> Point:
    obj = _read(path, "ecc-public")
    return Point(int(obj["x"], 16), int(obj["y"], 16))


def save_signature(path: str, sig: Tuple[int, int]) -> None:
    r, s = sig
    _write(path, {"type": "ecdsa-signature", "curve": CURVE_NAME, "r": hex(r), "s": hex(s)})


def load_signature(path: str) -> Tuple[int, int]:
    obj = _read(path, "ecdsa-signature")
    return int(obj["r"], 16), int(obj["s"], 16)
