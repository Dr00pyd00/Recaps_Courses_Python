from pathlib import Path
import sys
import os
import subprocess
import re

# prendre un dossier en argv 
if len(sys.argv) != 2:
    exit("You need specify a directory to analyse")
DIR = Path(sys.argv[1])
    
    # chceck si c'est bien un dir:
if not DIR.is_dir():
    exit(f"{DIR} is not a directory...")

print(f"Analysing Python Files in : {DIR} ...\n")


# liste tout les fichiers pythons
p1 = subprocess.Popen(
        ["ls", DIR],
        stdout=subprocess.PIPE,
        text=True,
        )
if p1.stdout:
    for line in p1.stdout:
        line = line.strip()
        #print(repr(line))
        if line.endswith(".py"):
            full_path = DIR / line
            print(f"full_path => {full_path}")
            pc = subprocess.Popen(
                    ["wc","-l",full_path],
                    text=True,
                    stdout=subprocess.PIPE,
                    )
            for full_line in pc.stdout:
                #print(repr(full_line))
                print(f"test split = {full_line.split()[0]}")
                print(full_line.split())
                motif = "^\d+(?=\s)"
                resultat = re.search(motif, full_line)
                print(f"contient {resultat.group()} ligne(s)")


            pc.stdout.close()
            print()

# pour chaque fichier compter les lignes 

