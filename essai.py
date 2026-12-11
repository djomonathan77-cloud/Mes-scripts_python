import hashlib

def hasher(mot: str, algorithme: str = "sha256") -> str:
    """Hache une chaîne de caractères selon l'algorithme choisi (md5, sha1, sha256, sha512)."""
    algorithme = algorithme.lower()
    if algorithme not in hashlib.algorithms_guaranteed:
        raise ValueError(f"Algorithme '{algorithme}' non supporté.")
        
    return hashlib.new(algorithme, mot.encode("utf-8")).hexdigest()

print(hasher("Nathan"))
