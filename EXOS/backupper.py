from datetime import datetime
import sys
from pathlib import Path
import shutil
import subprocess

# ====== date clean for horodateur 
my_date = str(datetime.now())
clean_date = (my_date
        .replace(" ","_")
        .replace("-","_")
        .replace(":","_")
        .replace(".","_")
        )

# prend un dossier en arg
if len(sys.argv) < 2:
    print(" You need to specify a directory to save!\n\n=> backupper <dir_name>")
elif len(sys.argv) > 2:
    print("too many arguments , need One only!\n\n=> backupper <dir_name>")

root_dir = sys.argv[1]

# tester si il existe et si c'est un dir:
root_dir_path = Path(root_dir)
existing_root_dir = root_dir_path.exists()
root_is_dir = root_dir_path.is_dir()

if not existing_root_dir:
    print(f"error -> {root_dir_path} not exist.")
    exit(-1)
if not root_is_dir:
    print(f"error -> {root_dir_path} is NOT a directory!")
    exit(-2)

print(f"\tStarting to backup : {root_dir_path} ...\n")


count_file = 0;
# liste tout les fichiers dedans 
def list_the_dir(path: Path, counter:int)->int:
    for element in path.iterdir():
        if not element.is_dir():
            print(element)
            counter += 1
        else:
            # creer le new path  du dir enefant:
            child_path_dir = path / element.name
            counter = list_the_dir(path=child_path_dir, counter=counter)
    return counter 

print("All the files to save:\n")
total_files_count = list_the_dir(path=root_dir_path,counter=count_file)
print(f"\nTotal files = {total_files_count}\n")
print()



# creer un dossier backup horodaté
backup_path = Path("/home/kottak/backup/") 
backup_path_dir = backup_path / (str(root_dir_path.name) + "_" + "backup" + "_" + clean_date)



# copie tout les fichiers dedans :
try:
    shutil.copytree(root_dir_path, backup_path_dir, dirs_exist_ok=True)
    print(f"SUCCESS backup created on : {backup_path_dir}")
except Exception as e:
    print(f"error to copy backup: {e}")


# voir la taille du backup dossier:
res = subprocess.run(["du", "-sh", str(backup_path_dir)], capture_output=True, text=True)
taille = res.stdout.split()[0]
print(f"\n\tTotal Size of Backup : {taille}\n")


# affiche un rapport:
        # combien de files
        # taille total
        
