#!/usr/bin/env python3 

import time
import sys
import os
from rich.console import Console
import col
import argparse
from scapy.all import *
import ipaddress


#Veriication des droits d'administation
if os.getuid() != 0 :

	print("Vous devez être administrateur")
	
	sys.exit(1)

parse = argparse.ArgumentParser(description = f"WiScan ({col.CYAN}WIFI-SCANNER{col.RESET}) est un scanner reseau permettant de decouvrir les hotes actifs sur un reseau. Actuellement en version {col.GRAS_ROUGE}v1.2{col.RESET},cette verion permet ainsi de decouvrir les IP locales ainsi que les MAC de chaque hôtes actif." , epilog = f"Ex: sudo python3 WiScan -r [{col.GRAS_VIOLET}reseau{col.RESET}] {col.GRAS_ROUGE}/{col.RESET} sudo ./WiScan.py -r [{col.GRAS_VIOLET}resseau{col.RESET}]")

#J'ajoute la régle '--reseau' qui sera obligatoire
parse.add_argument("-r","--reseau",help="Le reseau a scanner pour decouvrir les hotes actifs" , required = True , type=str)

#On recupere les données entrées par l'utilisateur
arguments_utilisateur = parse.parse_args()

#Recuperation de l'addresse reseau proprement
plage_reseau = arguments_utilisateur.reseau

#Je verifie qu'il s'agisse bien d'un format valide d'addresse reseau
try :

	ipaddress.ip_network(plage_reseau , strict = False)

except ValueError:

	print(f"Veuillez entrer une plage de reseau valide !")
		
	sys.exit(1)
	
print( rf"""{col.GRAS_CYAN}
 █████   ███   █████  ███   █████████                               
░░███   ░███  ░░███  ░░░   ███░░░░░███                              
 ░███   ░███   ░███  ████ ░███    ░░░   ██████   ██████   ████████  
 ░███   ░███   ░███ ░░███ ░░█████████  ███░░███ ░░░░░███ ░░███░░███ 
 ░░███  █████  ███   ░███  ░░░░░░░░███░███ ░░░   ███████  ░███ ░███ 
  ░░░█████░█████░    ░███  ███    ░███░███  ███ ███░░███  ░███ ░███ 
    ░░███ ░░███      █████░░█████████ ░░██████ ░░████████ ████ █████
     ░░░   ░░░      ░░░░░  ░░░░░░░░░   ░░░░░░   ░░░░░░░░ ░░░░ ░░░░░ 
{col.RESET}                                                                 
{"="*69}               
      {col.GRAS_VERT}Wifi Scanner v1.2{col.RESET}		              {col.GRAS_ROUGE}By Horus{col.RESET}
 	                                                                                                                                        
    				"""
)

#Ici on capture le temps de debut de du script
debut_du_scan = time.perf_counter()

console = Console()

paquet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=plage_reseau)

#Un peu de design en attente
with console.status("[bold white]Scan des appreils actifs...[/]", spinner="line"):
	
	reponse , non = srp(paquet , verbose = 0 ,timeout = 1 , iface = "vboxnet0")
	
	for envoi , reception in reponse :
		
		IP = reception.psrc
		
		MAC = reception.hwsrc
		
		print(f"IP : {IP} | MAC : {MAC}")

#Ici on capture le temps de fin	 de du script
fin = time.perf_counter()

#Le temps mis par le script
f= fin-debut_du_scan

#:.2f pour ne valider que chiffres aprés la virgule
print(f"\nLe script a duré {f:.2f} secondes")
