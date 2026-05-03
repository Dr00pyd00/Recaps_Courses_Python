# OS 
import os

######################### VARIABLES ###########################

# env variable:

    #echo $HOME
print(f"echo $HOME -> {os.environ["HOME"]} \n")
    #echo $PATH
print(f"echo $PATH -> {os.environ["PATH"]} \n")
    #echo $USER
print(f"echo $USER -> {os.environ["USER"]} \n")


    # get pour secure une valeur par defaut
print(f"echo une variable inexistante -> {os.environ.get("BLBLBLB", "valeur defaut")} \n")


# DOTE ENV :
from dotenv import load_dotenv

print(f"AVANT load_dotenv $HOME -> {os.environ["HOME"]} \n")
    # de base ca override pas les globals env !
load_dotenv(override=True)
print(f"APRES load_dotenv $HOME -> {os.environ["HOME"]} \n")



####################### OUTILS #############################

print(f" Repertoire courant -> {os.getcwd()}")        # pwd
print(f" PID courant -> {os.getpid()}")               # identitfiant du process python en cours 
#print(f" Nom de l'user connecté -> {os.getlogin()}")  # nom de l'user connecté  ( marche pas sur wsl)
print(f" Nombre de CPU -> {os.cpu_count()}")          # nombre de cpu


# liste le contenu du dossier courant:
list_dossier_courant = os.listdir(".")
print(f"liste dossier courant (str) -> {list_dossier_courant}")

# savoir si un fichier existe :
existing = os.path.exists("/home")
print(f"bool d'existing pour dossier courant -> {existing}")
