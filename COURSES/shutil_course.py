import shutil 
import subprocess
from pathlib import Path


# creer un file :
with open("fichier1.txt", "w") as file:
    file.write("Salut c le fichier UN\n\n")

print("fichier creer")


# checker si il existe
path_folder = Path("/home/kottak/Python/recap/")
print(f"path folder => {path_folder}")
path_file1 = path_folder / "fichier1.txt"
print(f"path_file1 => {path_file1}")

existing_f1 = path_file1.exists()
if existing_f1:
    print("f1 existe bien")
else:
    print("le f1 existe pas !")

# faire une copie sous un autre nom :
path_copy_f1 = path_folder / "copy_file1.txt"

shutil.copy2(path_file1, path_copy_f1)
print("copy faite")

# tester si la copie a marcher:
existing_copy = path_copy_f1.exists()
if existing_copy:
    print("la copy exist")
else:
    print("la copie existe PAS")


