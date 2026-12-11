#!/usr/bin/env python3
import gzip
from pathlib import Path
import sys
import time
from rich.console import Console

console = Console()

BANNIERE = r"""
 _______                       __                                     
|       \                     |  \                                    
| $$$$$$$\  ______    _______ | $$   __  __    __   ______   __    __ 
| $$__| $$ /      \  /       \| $$  /  \|  \  |  \ /      \ |  \  |  \
| $$    $$|  $$$$$$\|  $$$$$$$| $$_/  $$| $$  | $$|  $$$$$$\| $$  | $$
| $$$$$$$\| $$  | $$| $$      | $$   $$ | $$  | $$| $$  | $$| $$  | $$
| $$  | $$| $$__/ $$| $$_____ | $$$$$$\ | $$__/ $$| $$__/ $$| $$__/ $$
| $$  | $$ \$$    $$ \$$     \| $$  \$$\ \$$    $$ \$$    $$ \$$    $$
 \$$   \$$  \$$$$$$   \$$$$$$$ \$$   \$$ _\$$$$$$$  \$$$$$$   \$$$$$$ 
					      | $$
                                        |  \__| $$                    
                                         \$$    $$                    
                                          \$$$$$$                     
                                                      By Horus   
"""

def trouver_rockyou() -> Path:
    """Localise rockyou.txt ou sa version compressée .gz sur Kali."""
    chemin_txt = Path("/usr/share/wordlists/rockyou.txt")
    chemin_gz = Path("/usr/share/wordlists/rockyou.txt.gz")

    if chemin_txt.exists():
        return chemin_txt
    if chemin_gz.exists():
        return chemin_gz
    raise FileNotFoundError("Fichier rockyou introuvable dans /usr/share/wordlists/.")

def rechercher_mot(chemin: Path, cible: str) -> tuple[bool, int, float]:
    """Cherche le mot dans le fichier (txt ou gz) et renvoie (trouvé, ligne, durée)."""
    debut = time.perf_counter()
    
    # Ouvre avec gzip si le fichier est compressé, sinon ouverture classique
    ouvreur = gzip.open if chemin.suffix == ".gz" else open

    with ouvreur(chemin, "rt", encoding="utf-8", errors="ignore") as fichier:
        for numero_ligne, ligne in enumerate(fichier, start=1):
            if ligne.rstrip("\r\n") == cible:
                return True, numero_ligne, time.perf_counter() - debut

    return False, 0, time.perf_counter() - debut

def main() -> None:
    try:
        chemin_wordlist = trouver_rockyou()
    except FileNotFoundError as err:
        console.print(f"[bold red][!] Erreur :[/] {err}")
        sys.exit(1)

    console.print(f"[bold cyan]{BANNIERE}[/]")
    console.print(f"Wordlist chargée : [dim]{chemin_wordlist}[/]")
    console.print("Tapez [bold yellow]***[/] pour quitter.\n")

    while True:
        try:
            mot_de_passe = input("Entrez un mot à rechercher : ")
        except KeyboardInterrupt:
            console.print("\n[yellow][!] Fermeture du programme.[/]")
            sys.exit(130)

        if mot_de_passe == "***":
            console.print("\n[bold yellow]Au revoir ![/]")
            break

        if not mot_de_passe:
            continue

        with console.status("[bold white]Recherche dans la wordlist...[/]", spinner="dots"):
            trouve, ligne, duree = rechercher_mot(chemin_wordlist, mot_de_passe)

        if trouve:
            console.print(
                f"[bold green][+][/] [bold white]{mot_de_passe}[/] trouvé à la ligne "
                f"[cyan]#{ligne:,}[/] en [dim]{duree:.3f}s[/].\n"
            )
        else:
            console.print(
                f"[bold red][-][/] [bold white]{mot_de_passe}[/] est absent de la wordlist "
                f"[dim](analysé en {duree:.3f}s)[/].\n"
            )

if __name__ == "__main__":
    main()
