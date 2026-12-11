#!/usr/bin/env python3 

import time
import sys
import os
from rich.console import Console
import col
import argparse
from scapy.all import *
import ipaddress
import sys

if "linux" in sys.platform() :
	
	#On verifie que l'utilisateur l'execute en tant que root
	if os.getuid() != 0 :
	
		print("Vous devez être administrateur")
		
		sys.exit(1)

parse = argparse.ArgumentParser(description = f"WiScan ({col.CYAN}WIFI-SCANNER{col.RESET}) est un scanner reseau permettant de decouvrir les hotes actifs sur un reseau. Actuellement en version {col.GRAS_ROUGE}v1.3{col.RESET},cette verion permet ainsi de decouvrir les IP locales ainsi que les MAC de chaque hôtes actifs." , epilog = f"Ex: {col.RESET} sudo ./WiScan.py -r [{col.GRAS_VIOLET}resseau{col.RESET}] -i [{col.GRAS_CYAN}interface_reseau{col.RESET}]")

#Ajout la régle '--reseau' qui sera obligatoire
parse.add_argument("-r","--reseau",help="Le reseau a scanner pour decouvrir les hotes actifs" , required = True , type=str)

#Ajout de la régle pour l'interface avec wlan0 par defaut
parse.add_argument("-i","--inter", metavar = "I-FACE" , help="Interface a utiliser (wlan0 par défaut)" , type=str , default = "wlan0")

#On recupere les données entrées par l'utilisateur
arguments_utilisateur = parse.parse_args()

#Récuperation de l'addresse hôte
plage_reseau = arguments_utilisateur.reseau

#Recupération de l'interface
face = arguments_utilisateur.inter

#Je verifie qu'il s'agisse bien d'un format valide d'addresse reseau
try :

	ipaddress.IPv4Address(plage_reseau , strict = False)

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
      {col.GRAS_VERT}Wifi Scanner v1.3{col.RESET}		              {col.GRAS_ROUGE}By Horus{col.RESET}
 	                                                                                                                                        
    				"""
)

#Ici on capture le temps de debut de du script
debut_du_scan = time.perf_counter()

console = Console()

#Construction du paquet brique par brique
paquet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=plage_reseau)

#Un peu de design pour l'attente
with console.status("[bold white]Scan des appreils actifs...[/]", spinner="line"):
	
	#srp renvoi deux arguments : la reponse de l'hôte distant ou son maqnue de reponse
	reponse , non = srp(paquet , verbose = 0 ,timeout = 1  , iface = face)
	
	#Envoi : de moi vers l'hôte ; reception : de l'hôte vers moi
	for envoi , reception in reponse :
		
		#.psrc pour l'IP
		IP = reception.psrc
		
		#.hwsrc pour la MAC
		MAC = reception.hwsrc
		
		print(f"IP : {IP} | MAC : {MAC}")

#Ici on capture le temps de fin	 de du script
fin = time.perf_counter()

#Le temps mis par le script
f= fin-debut_du_scan

#:.2f pour ne valider que 2 chiffres aprés la virgule
print(f"\nLe script a duré {f:.2f} secondes")
