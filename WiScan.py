#!/usr/bin/env python3

import argparse
import ipaddress
import os
import sys
import time

import col

try:
    from rich.console import Console
except ImportError:
    Console = None

try:
    from scapy.all import ARP, Ether, srp
    from scapy.error import Scapy_Exception
except ImportError:
    ARP = Ether = srp = None
    Scapy_Exception = Exception


def build_parser():
    parser = argparse.ArgumentParser(
        description=(
            f"WiScan ({col.CYAN}WIFI-SCANNER{col.RESET}) est un scanner "
            "reseau permettant de decouvrir les hotes actifs."
        ),
        epilog="Exemple : sudo ./WiScan.py -r 192.168.1.0/24 -i wlan0",
    )
    parser.add_argument(
        "-r",
        "--reseau",
        required=True,
        help="Plage IPv4 a scanner, par exemple 192.168.1.0/24",
    )
    parser.add_argument(
        "-i",
        "--inter",
        metavar="I-FACE",
        default="wlan0",
        help="Interface reseau a utiliser (wlan0 par defaut)",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        metavar="SECONDES",
        type=float,
        default=1.0,
        help="Temps d'attente des reponses ARP (1 seconde par defaut)",
    )
    return parser


def print_banner():
    print(rf"""{col.GRAS_CYAN}
 █████   ███   █████  ███   █████████
░░███   ░███  ░░███  ░░░   ███░░░░░███
 ░███   ░███   ░███  ████ ░███    ░░░
 ░███   ░███   ░███  ░░███ ░░█████████
 ░░███  █████  ███   ░███  ░░░░░░░███
  ░░░█████░█████░    ░███  ███░░█████
{col.RESET}
{"=" * 69}
      {col.GRAS_VERT}Wifi Scanner v1.3{col.RESET}              {col.GRAS_ROUGE}By Horus{col.RESET}
""")


def main(argv=None):
    if sys.platform.startswith("linux") and hasattr(os, "geteuid"):
        if os.geteuid() != 0:
            print("Erreur : vous devez executer WiScan avec les droits administrateur.")
            return 1

    args = build_parser().parse_args(argv)

    if args.timeout <= 0:
        print("Erreur : le timeout doit etre superieur a 0.")
        return 1

    try:
        network = ipaddress.ip_network(args.reseau, strict=False)
    except ValueError:
        print("Erreur : veuillez entrer une plage IPv4 valide (ex. 192.168.1.0/24).")
        return 1

    if not isinstance(network, ipaddress.IPv4Network):
        print("Erreur : seul le protocole IPv4 est pris en charge.")
        return 1

    missing_dependencies = []
    if Console is None:
        missing_dependencies.append("rich")
    if srp is None:
        missing_dependencies.append("scapy")
    if missing_dependencies:
        print(
            "Erreur : dependances manquantes : "
            + ", ".join(missing_dependencies)
            + ". Installez-les avec : pip install -r requirements.txt"
        )
        return 1

    print_banner()

    started_at = time.perf_counter()
    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=str(network))
    console = Console()

    try:
        with console.status(
            "[bold white]Scan des appareils actifs...[/]",
            spinner="line",
        ):
            answered, unanswered = srp(
                packet,
                verbose=0,
                timeout=args.timeout,
                iface=args.inter,
            )
    except (Scapy_Exception, OSError, ValueError, RuntimeError) as error:
        print(
            f"\nErreur : le scan a echoue sur l'interface "
            f"'{args.inter}' : {error}"
        )
        return 1

    hosts = {}
    for sent, received in answered:
        ip = getattr(received, "psrc", None)
        mac = getattr(received, "hwsrc", None)
        if ip and mac:
            hosts[ip] = mac

    for ip in sorted(hosts, key=ipaddress.IPv4Address):
        print(f"IP : {ip} | MAC : {hosts[ip]}")

    if not hosts:
        print("Aucun appareil actif detecte.")

    elapsed = time.perf_counter() - started_at
    print(f"\nLe script a dure {elapsed:.2f} secondes")
    print(f"Appareils actifs trouves : {len(hosts)}")
    print(f"Paquets ARP sans reponse : {len(unanswered)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
