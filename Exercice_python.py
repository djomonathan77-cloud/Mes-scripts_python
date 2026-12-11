def ojectif_programe():

        '''
        ----LES LIMITES DE MON SCRIPT ACTUELLEMENT-----

        -Dans hashe():

                -->Je veux pouvoir permettre a l'utilisateur de choisir le format du hash
                        grâce ""hashlib.algorithms_available""

        -Dans cookie():

                -->

        -Dans identification():

                #-->Je veux pouvoir enregistré les uilisateurs ainsi que leur mot de passe
                        dans un fichier que je vais consulter pour valider ou non 
                        l'identification

                #-->Lui donner un cookie grace à ma fonction cookie()
                
                -->Verifier son identification
                        grace a ce cookie pour sa prochaine connexion

                -->Permettre l'ajout de compte, hashage du mot de passe du nouveau compte,
                        lui donner un cookie et recommencer la boucle

                -->Ajouter un nombre d'essaie maximum

                -->Enregistrer les identifiants dans un JSON

        -Dans connexion():

                -->Obtenir la banniere (service , version du logiciel) d'un service grâce à une requête appropriée 

                #--> L'ajout d'un multi-threade avec le module concurrent.futtures

        -Dans recherche():

                -->Ameliorer les formats de recherche des •Emails , •numeros de telephone , IPs , •hashs
                        et les retourner au programme

                -->Pourvoir lire le contenu des fichiers en fonctions de leurs extensions 
                        et de faire les recherches neccessaires

        -Dans copie_fichiers_python():

                -->Régler le problème des anti-slash dans le chemin_initial du dossier

                --> Ajouter un recherche approndis avec glob() et rglob() de Path

                -->Deplacer les fichiers voulu selon plusieurs critere personnalisable (extensions , poids , noms)
                        dans un dossier soit a creer , soit dans un dossier existant ou 
                        dans une clé USB lors de son lancement sur cette clé

        -Dans niveau_de_mot_passe():

                #-->Le mot doit contenir au moins 8 caracteres , au moins 2 chiffres , au moin un symbole

                -->Verifier si l'idée du mot (nom , prenom , lieu , date) ne se trouve pas dans un 
                        dictionnaire de mot de passe (Rockyou actuellement)

        -Dans crackeur_de_hashe():

                -->Reconnaitre le hash utilisé

                #-->Cracker ce hash grâce à un dictionnaire de mot de passe(Rockyou actuellement)

                -->Resortir le hash d'un fichier chiffré

        ------LES IDEES DE SCRIPT À FAIRE------

        #-Une fonction qui cherche les fichiers du même type, creer un dossier personnaliser pour eux 
                et les deplace a l'interieur  

        -Une fonction pour l'encodage

        -Creation d'un dictionnaire de mot de passe personnalisé 
        
        -Creation d'un programme qui fouille l'integralité d'un pc à la recherche de fichiers specifique

        -Programme qui calcul l'empreinte des fichiers d'un dossier et alerte en cas de modification , d'ajout ou de suppression
        
        '''

import hashlib
import secrets
import getpass
import socket
import string
import ipaddress
import re
from pathlib import Path  
import shutil
from concurrent.futures import ThreadPoolExecutor
import argparse



def style(mot: str , couleur: str = "VERT") -> str:

        if not isinstance(couleur , str) :

                raise TypeError("Entrer un style sous forme de chaine de caracter svp !")

        toutes_couleurs = {
        
        "RESET" :  "\033[0m",
        
        "GRAS": "\033[1m",

        "SOULIGNE": "\033[4m",

        "CLIGNOTE": "\033[5m",

        "NOIR": "\033[0;30m",

        "ROUGE": "\033[0;31m",

        "VERT": "\033[0;32m",

        "JAUNE": "\033[0;33m",

        "BLEU": "\033[0;34m",

        "VIOLET": "\033[0;35m",

        "CYAN": "\033[0;36m",

        "BLANC": "\033[0;37m",

        "gras_ROUGE": "\033[1;31m",

        "gras_VERT": "\033[1;32m",

        "gras_JAUNE": "\033[1;33m",

        "gras_BLEU": "\033[1;34m",

        "gras_CYAN": "\033[1;36m",

        "gras_BLANC": "\033[1;37m",

        "fond_ROUGE": "\033[41m",

        "fond_VERT": "\033[42m",

        "fond_JAUNE": "\033[43m",

        "fond_BLEU": "\033[44m",

        "fond_VIOLET" : "\033[45m",

        "fond_CYAN" : "\033[46m",

        "fond_BLANC" : "\033[47m"
        }

        if couleur not in toutes_couleurs:

                raise KeyError("Nous n'avons pas ce style !")

        return (f"{toutes_couleurs[couleur]}{mot}{toutes_couleurs["RESET"]}")

def hashe(mot: str) -> str:

        if not isinstance(mot , str ):

                raise TypeError("Veuillez entrer uniquement des chaines de caractere svp !")

        return hashlib.sha256(mot.encode('utf-8' , errors="ignore")).hexdigest()

def cookie(numero: int = 15) -> str:
 
        if not isinstance(numero , int):

                raise TypeError("Veuillez entrer un nombre svp !")

        if numero <=0 :

                raise ValueError("Uniquement des valeurs positives !")

        return secrets.token_hex(numero)

def identification() -> str:


        chemin = Path("~/Desktop/Projets python/nom_pass.txt").expanduser()
        
        try:
                
                nom = input("Entrer votre nom ici: ").lower().strip()

                mot_pass = input("Ton mot de passe: ").strip()
        
        except KeyboardInterrupt:

                return ()

        if not nom: #On verifie que l'utilisatuer ait bien entré au moin un caractére different d'un espace

                print ("Entrer votre nom svp !")

                return ()

        if not mot_pass:

                print ("Entrer votre mot de passe !")

                return ()

        try :

                with open(chemin , "r" , encoding='utf-8') as fichier:
                        
                        for ligne in fichier:
                                
                                mots_ligne = ligne.split()
                                
                                if len(mots_ligne) >= 3 :

                                        if secrets.compare_digest(nom , mots_ligne[0]) and secrets.compare_digest(hashe(mot_pass) , mots_ligne[2]):
  
                                                print (f"Bienvenue Mr. {nom.capitalize()}, voici votre cookie d'authentification [ {cookie()} ], RETENEZ-LE !!!")
                                                #return True au besoin

                                                return ()

                                        else :

                                                continue

                        print("Nom ou mot de passe incorrect !")
                        #return False au besoin

        except FileNotFoundError :

                return "Le fichier pour l'authentification n'existe pas ou est corrompu !"

def scan_1_port(port:int) -> int|bool:

        if not isinstance(ip , str):

                raise TypeError("L'ip doit etre sous forme de chaîne de caractere")
         
        try:
        
                ipaddress.IPv4Address(ip)

        except ipaddress.AddressValueError:

                raise ipaddress.AddressValueError("IP invalide !")

        if not isinstance(port , int):

                raise TypeError("Le port doit etre un nombre positif !")
                
        if port < 0 or port > 65535:

                raise OverflowError("Les port vont de 0 à 65535")

        else:
        
                with socket.socket(socket.AF_INET , socket.SOCK_STREAM) as scan:

                        scan.settimeout(0.5)

                        if scan.connect_ex((ip , port)) == 0:
                                '''
                                try:

                                        scan.sendall(b"Bonjour")

                                        reponse = scan.recv(1024).decode('utf-8' , errors = "ignore")

                                except ConnectionResetError :

                                        return "Connexion Interrompue !"

                                except TimeoutError :

                                        return "Aucune baniére !"

                                if reponse :

                                        return reponse'''

                                return f"{port}" 

                        return None 

def scanner_de_ports(nombre_ports: int, ouvriers: int = 25) -> str|None:
        
        if not isinstance(nombre_ports , int):

                raise TypeError("Le nombre de port doit être un caractére strictement numerique !")

        if not isinstance(ouvriers , int):

                raise TypeError("Le nombre d'ouvriers doit être un nombre !")
                
        ports = range(1,nombre_ports+1)

        with ThreadPoolExecutor(max_workers=ouvriers) as executeur :

                try :

                        for port in executeur.map(scan_1_port , ports) :

                                if port is not None :
                                        
                                        print(f"|{style(f'{port:<6}')} | {style("OUVERT" , "gras_BLEU")} |") #f"|{style(f'{port:<7}')}

                except KeyboardInterrupt :

                        return None

def recherche(texte: str) -> str:

        if not texte.strip() :

                return "Vous n'avez rien saisie !"

        numeros = re.findall(r'\b(?:\+237|237)?\s*6(?:[\s.-]*[0-9]){8}\b' , texte)

        if not numeros :

                return "Aucun numéro trouvé !"

        numeros_trouvés = ""

        for i in numeros :

                numeros_trouvés += i +  " "

        return numeros_trouvés.strip()

def copie_fichiers_python(chemin_initial: str ) -> str:

        if not isinstance(chemin_initial , str):

                raise TypeError("Veuillez entrer un chemin de dossier sous forme de chaine de carctere svp !")

        chemin_converti = Path(chemin_initial).expanduser()

        if not chemin_converti.exists():

                raise FileNotFoundError("Le dossier ou fichier n'existe pas !")

        if not chemin_converti.is_dir():

                raise NotADirectoryError("Ceci n'est pas un dossier !")

        fichiers_python = []
        
        for i in chemin_converti.rglob("*"):

                if i.is_file() and i.suffix.lower() == ".py":

                        fichiers_python.append(i)

        if not fichiers_python:

                return f"Pas de fichier de ce type dans ce dossier '{chemin_converti.name}' ! "

        nouveau_dossier_python = chemin_converti / "FicHieRs_PyThOn"

        nouveau_dossier_python.mkdir(exist_ok=True , parents=True)

        nombre_fichiers = 0

        for fichiers in fichiers_python:

                destination_fichier = nouveau_dossier_python / fichiers.name

                try:

                        shutil.copy2(fichiers,destination_fichier) #fichier.rename(destination_fichier) pour la deplacement des fichiers

                        nombre_fichiers += 1 

                except (PermissionError , OSError):

                        continue

        return f'Dossier {nouveau_dossier_python.stem} crée et copie de {nombre_fichiers} fichiers avec succés !'

def niveau_de_mot_passe(mot: str) -> str:

        if not mot:

                return("Vous n'avez rien entrer")
        
        if len(mot) < 8 :
        
                return "Votre mot doit contenir au moins 8 caracteres"

        if len(re.findall(r'[0-9]' , mot)) < 2 :

                return "Au moins 2 chiffres"

        if len(re.findall(r'[-_+\.?!-]',mot)) < 1 :

                return "Au moin un symbole (-_+.?!)"

        return f"Votre mot est correct !"

def crackeur_de_hashe() -> str:

        try :

                hash_brut = input("Entre ton hash ici: ").lower().strip()

        except KeyboardInterrupt :

                return ""

        if re.search(r"\b(?:[a-fA-F0-9]{32}|[a-fA-F0-9]{40}|[a-fA-F0-9]{64}|[a-fA-F0-9]{128})\b" , hash_brut):

                chemin = Path("C:/Users/user/Desktop/Projets python/mot_possible.txt").expanduser()

                with open (chemin , "r" , encoding="utf-8") as fichier:

                        for ligne in fichier :

                                if len(ligne.split()) >=1:

                                        mot = ligne.split()[0].strip()

                                        if secrets.compare_digest(hash_brut , hashe(mot)):

                                                return f"Mot trouvé: {mot}"

        return f"Dsl , le mot de ce hash ne se trouve pas dans notre dictionnaire!"

if __name__ == "__main__":

	parse = argparse.ArgumentParser(description = "Scan")

	parse.add_argument("-i" , "--ip" , help = "L'hôte a scanner")

	parse.add_argument("-p" , "--ports" , help = "Le nombre de ports a scanner !" , default = 100)

	parse.add_argument("-t" , "--thread" , help = "Le nombre de Threads")

	argmunents_utilisateur = parse.parse_args()

	ip = argmunents_utilisateur.ip

	nombre_ports = argmunents_utilisateur.ports

	ouvriers = argmunents_utilisateur.thread

	scanner_de_ports(int(nombre_ports))

