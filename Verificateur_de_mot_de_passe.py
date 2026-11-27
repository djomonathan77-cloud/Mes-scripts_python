#!/usr/bin/env python3

import re
import col
import colorama
from colorama import Style 
from rich.console import Console
import time
import getpass
import sys

#Pour eviter la bavure des couleurs apres chaque print()
colorama.init(autoreset=True)

console = Console()

print(rf"""{col.GRAS_VERT}
            ,#
          .###
     .#' .####   .#.
   r##:  :####   ####.
  +###;  :####  ######C
  :####:  #### ,######".#.
.# :####. :### #####'.#####.
##: `####. ### ###'.########+.
#### `####::## ##'.#######+'
 ####+.`###i## #',####:'
 `+###MI`##### 'l###:'
   `+####+`### ;#E'
      `+###:## #'          
         `:### '
           '##
            ';      
{col.RESET}            
   {col.BLEU}v1.0{col.RESET}                {col.ROUGE}By Horus{col.RESET}

""")

while True :

	try :
		
		#getpass.getpass() pour masquer le message entré par l'utilisateur
		mot = getpass.getpass("Entre votre mot de passe ici : ")

	#La capture de l'erreur de sortie d'urgence ^C
	except KeyboardInterrupt : 	
		
		sys.exit(1)
		
	except Exception :
	
		print("Desolé, nous avons rencontrer un probléme !")
		
		sys.exit(1)
		
	else :	
		
		#Ici on verifie que la longueur du mot de passe doit être superieur a 4
		longueur = len(mot) 
		
		#Ici on verifie que le mot de passe contienne au moins 2 chiffres
		chiffre = len(re.findall(r"[0-9]",mot)) >= 2
		
		#Ici on verifie que le mot passe ait au moins une lettre majuscule 
		Maj = re.search(r"[A-Z]",mot)
		
		symbole = len(re.findall(r"[_?!+]",mot)) >= 1
			
		with console.status("[bold red][/]", spinner="dots"):
		
			time.sleep(1.5)
		
		'''
		Si la longueur du mot de passe est superieure à 8
		Si ch ne renvoie pas un None pour dire qu'il a trouvé au moins 2 chiffres
		Si Maj ne renvoie pas un None pour dire qu'il a trouvé au moins une majuscule
		'''
		if longueur >= 8 and chiffre and " " not in mot and Maj is not None and symbole :
			
			print(f"[{col.GRAS_VERT}✓{col.RESET}]  Votre mot de passe est correct !")
			
			break
			
		else :			
				
			if longueur < 8 :	
			
				print(f"[{col.GRAS_ROUGE}✗{col.RESET}]  Veuillez entrer au moins 8 caracteres")
				
			if Maj is None :	
			
				print(f"[{col.GRAS_ROUGE}✗{col.RESET}]  Au moins une majuscule")	
				
				
			if " " in mot :
				
				print(f"[{col.GRAS_ROUGE}✗{col.RESET}]  Pas d'espace svp")
				
			if not chiffre:
				
				print(f"[{col.GRAS_ROUGE}✗{col.RESET}]  Deux chiffres dans votre mot de passe")
				
			if not symbole :	
			
				print(f"[{col.GRAS_ROUGE}✗{col.RESET}]  Au moins un symbole ({Style.BRIGHT}_?!+{Style.RESET_ALL})")
				
			
			continue
		
