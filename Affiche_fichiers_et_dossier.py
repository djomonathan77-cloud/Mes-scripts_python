#!/usr/bin/env python3
"""
Explorateur d'arborescence système en ligne de commande.
Auteur : Horus
"""

import argparse
from pathlib import Path
import sys
import time
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.tree import Tree


class ExplorateurFichiers:
    """Gère le parcours récursif et le rendu visuel d'un répertoire."""

    def __init__(self, afficher_caches: bool = False, delai_animation: float = 0.03) -> None:
        self.console = Console()
        self.afficher_caches = afficher_caches
        self.delai = delai_animation
        
        # Compteurs statistiques
        self.total_dossiers = 0
        self.total_fichiers = 0
        self.taille_totale = 0

    @staticmethod
    def formater_taille(taille_octets: int) -> str:
        """Convertit une taille en octets vers une unité lisible."""
        taille = float(taille_octets)
        for unite in ("o", "Ko", "Mo", "Go", "To"):
            if taille < 1024.0:
                return f"{taille:.1f} {unite}" if unite != "o" else f"{int(taille)} o"
            taille /= 1024.0
        return f"{taille:.1f} Po"

    def _parcourir(self, chemin: Path, branche_parente: Tree, live: Live, profondeur_max: int, niveau: int = 0) -> None:
        """Méthode récursive interne construisant les nœuds de l'arbre."""
        if niveau >= profondeur_max:
            return

        try:
            elements = sorted(
                chemin.iterdir(),
                key=lambda p: (not p.is_dir(), p.name.lower())
            )
        except PermissionError:
            branche_parente.add("[dim italic red]Accès refusé[/]")
            return
        except OSError as err:
            branche_parente.add(f"[dim italic red]Erreur système ({err.strerror})[/]")
            return

        for element in elements:
            if not self.afficher_caches and element.name.startswith("."):
                continue

            # Gestion sécurisée des liens symboliques (évite les boucles infinies sous Linux)
            if element.is_symlink():
                try:
                    cible_lien = element.resolve(strict=False)
                    branche_parente.add(f"[italic cyan]🔗 {element.name}[/] [dim]-> {cible_lien}[/]")
                except OSError:
                    branche_parente.add(f"[italic red]🔗 {element.name} (lien cassé)[/]")
                continue

            if element.is_dir():
                self.total_dossiers += 1
                nouvelle_branche = branche_parente.add(f"[bold cyan]📁 {element.name}/[/]")
                if self.delai > 0:
                    live.refresh()
                    time.sleep(self.delai)
                self._parcourir(element, nouvelle_branche, live, profondeur_max, niveau + 1)

            elif element.is_file():
                try:
                    taille = element.stat().st_size
                    self.total_fichiers += 1
                    self.taille_totale += taille
                    taille_str = self.formater_taille(taille)
                    branche_parente.add(f"[white]📄 {element.name}[/] [dim]({taille_str})[/]")
                except OSError:
                    branche_parente.add(f"[dim white]📄 {element.name} (illisible)[/]")

                if self.delai > 0:
                    live.refresh()
                    time.sleep(self.delai / 2)

    def executer(self, cible: Path, profondeur_max: int) -> None:
        """Lance l'exploration et affiche le bilan final."""
        if not cible.exists():
            raise FileNotFoundError(f"Le chemin '{cible}' n'existe pas.")
        if not cible.is_dir():
            raise NotADirectoryError(f"Le chemin '{cible}' n'est pas un répertoire.")

        arbre = Tree(f"[bold white]📂 {cible.resolve()}[/]", guide_style="dim white")

        with Live(arbre, console=self.console, refresh_per_second=30) as live:
            self._parcourir(cible, arbre, live, profondeur_max)

        # Affichage du résumé statistique sobre
        resume = (
            f"[bold cyan]{self.total_dossiers}[/] dossiers  •  "
            f"[bold white]{self.total_fichiers}[/] fichiers  •  "
            f"Poids total : [bold green]{self.formater_taille(self.taille_totale)}[/]"
        )
        self.console.print()
        self.console.print(Panel(resume, border_style="dim white", expand=False))


def analyser_arguments() -> argparse.Namespace:
    """Configure et analyse les arguments de la ligne de commande."""
    parser = argparse.ArgumentParser(
        description="Explorateur d'arborescence de fichiers professionnel."
    )
    parser.add_argument(
        "chemin",
        nargs="?",
        default=str(Path.home() / "Bureau"),
        help="Répertoire cible à explorer (défaut : ~/Bureau)"
    )
    parser.add_argument(
        "-L", "--level",
        type=int,
        default=2,
        help="Profondeur maximale d'exploration (défaut : 2)"
    )
    parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="Inclure les fichiers et dossiers cachés"
    )
    parser.add_argument(
        "--fast",
        action="store_true",
        help="Désactiver le délai d'animation pour un affichage instantané"
    )
    return parser.parse_args()


def main() -> None:
    args = analyser_arguments()
    delai = 0.0 if args.fast else 0.03
    explorateur = ExplorateurFichiers(afficher_caches=args.all, delai_animation=delai)

    try:
        explorateur.executer(Path(args.chemin), profondeur_max=args.level)
    except (FileNotFoundError, NotADirectoryError) as err:
        explorateur.console.print(f"[bold red][!] Erreur :[/] {err}")
        sys.exit(1)
    except KeyboardInterrupt:
        explorateur.console.print("\n[yellow][!] Exploration interrompue par l'utilisateur.[/]")
        sys.exit(130)  # Code de sortie standard Linux pour SIGINT (Ctrl+C)


if __name__ == "__main__":
    main()
