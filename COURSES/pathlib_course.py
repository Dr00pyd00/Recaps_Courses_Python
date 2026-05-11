from pathlib import Path

# =========================================== # 
# ========== BASES ========================== #
# =========================================== # 


# verifier:
path = Path("/home/kottak") 
test_path = path / "Python"

print(f"test_path exist ? {test_path.exists()}") 
print(f"test_path is file ? {test_path.is_file()}") 
print(f"test_path is dir ? {test_path.is_dir()}") 
print()

# creer :
p = path / "Python" / "recap" / "path.txt"
print(f"p exist ? {p.exists()}") 

p.write_text("salut c pathlib!\n")

# lire :
contenu = p.read_text()
print(contenu)

inexistant_file = path / "jfzofjiziofj"

try:
    contenu2 = inexistant_file.read_text()
    print(contenu2)
except FileNotFoundError:
    print("fichier inexistant!")


# gestion dossiers parent :

par_path = path / "bob" / "baba" / "bubu" / "montexte.txt"

par_path.parent.mkdir(parents=True, exist_ok=True)

par_path.write_text("salut on est dans les dossiers chiants a la chaine")

print()

# =========================================== # 
# ========== NOTIONS ======================== #
# =========================================== # 

# lister conenu d'un dossier:

print("List avec iterdir() :" )
for element in path.iterdir():
    print(element)
    print(f" string name : {element.name}")

print()

#print("List des trucs .txt :")
#for file in path.rglob("*.txt"):
#    print(file)

    # plus propre:
for element in path.iterdir():
    if element.is_dir():
        print(f"Directory => {element}")
    elif element.is_file():
        print(f"File => {element}")

    # chercer les .txt avec iterdict :
print("\nLister les .txt avec iterdir:\n")
for element in path.iterdir():
    if element.suffix == ".txt":
        print(element)


# SUPPRIMER FILE OU DIR :

# file :
truc_a_delete = path / "pipi"
print(f"avant delete | pipi exist? {truc_a_delete.exists()}")
try:
    truc_a_delete.unlink()
except FileNotFoundError:
    print("deja deleted!")

print(f"apres delete | pipi exist? {truc_a_delete.exists()}")

# dossier :
n_dir = path / "poubelle" 
n_dir.mkdir(parents=True, exist_ok=True)
print(f"\nmon dossier poubelle existe ? {n_dir.exists() and n_dir.is_dir()}")
n_dir.rmdir()

print(f"\nmon dossier poubelle existe ? {n_dir.exists() and n_dir.is_dir()}")
print()

# savoir si un dir est vide ? 
n_dir = path / "poubelle" 
n_dir.mkdir(parents=True, exist_ok=True)

listing = []
for element in n_dir.iterdir():
    listing.append(element)
print(listing)
if listing == []:
    print("dossier vide...")

    # meilleur methode avec any:

if not any(n_dir.iterdir()):
    print("avec any: dossier vide")




