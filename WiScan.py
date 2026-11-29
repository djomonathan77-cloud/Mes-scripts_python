#!/usr/bin/env python3
import subprocess 
import re 
import time
import sys
import os
from rich.console import Console
import col
import argparse


#Veriication des droits d'administation
if os.getuid() != 0 :

	print("Vous devez être administrateur")
	
	#Ici on sors proprement du script et envoi un message d'erreur au systeme 
	sys.exit(1)

#Verification des arguments saisis par l'utilistaeur	
if len(sys.argv) < 2 :

	print("Veuillez entre une plage reseau a scanner")
	
	#Ici on sors proprement du script et envoi un message d'erreur au systeme
	sys.exit(1)

#Le premier argument saisi par l'utilisateur vaut 'plage_reseau'
parse = argparse.ArgumentParser(description = "WiScan")

parse.add_argument("-r","--reseau",help="Le reseau a scanner pour decouvri les hotes en ligne" , required = True)

arguments_utilisateur = parse.parse_args()

plage_reseau = arguments_utilisateur.reseau

if re.search(r'\b(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)/[0-9]{2}\b',plage_reseau) is None :
	
	print("Veuillez entrer une plage conforme")
	
	sys.exit(1)
	
banniere = rf"""{col.GRAS_CYAN}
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
      {col.GRAS_VERT}Wifi Scanner v1.0{col.RESET}		              {col.GRAS_ROUGE}By Horus{col.RESET}
 	                                                                                                                                        
    				"""

print(banniere)

#Ici on capture le temps de debut de du script
debut_du_scan = time.perf_counter()

console = Console()
 
try :
	with console.status("[bold white]Scan des appreils actifs...[/]", spinner="line"):
	
		#On lance le scan reseau en arriere plan 	
		scan_du_reseau = subprocess.Popen(["nmap","-sn",plage_reseau],
		stdout = subprocess.PIPE , #On capture la sortie standard
		stderr = subprocess.PIPE , #On capture l'erreur standard
		text =True )
		
		#La sortie standart vaut result_p et l'erreur standard vaut result_n 
		result_p , result_n = scan_du_reseau.communicate()
	
except KeyboardInterrupt :

	print("\nScan du reseau interrompu !")
	
	#Ici on sors proprement du script et envoi un message d'erreur au systeme		
	sys.exit(1)

else :		
	resultat = result_p.splitlines()

	ip = ""
	mac=""
	fabricant=""
	for ligne in resultat :	

		if "Nmap scan report for " in ligne :	
		
			mots = ligne.split() 
			
			ip = mots[-1].strip("()")
			
		if "MAC Address: " in ligne :
			
			mots2 = ligne.split()
			
			mac = mots2[2]
			
			fabricant = " ".join(mots2[3:]).strip("()")
			
			print(f"[IP : {ip} | MAC : {mac} | Fabricant : {fabricant} ]")

#Ici on capture le temps de fin	 de du script
fin = time.perf_counter()

#Le temps mis par le script
f= fin-debut_du_scan

#:.2f par ne valider que chiffres aprés la virgule
print(f"\nLe script a duré {f:.2f} secondes")
