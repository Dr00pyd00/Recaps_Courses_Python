from os import wait
import subprocess

# subprocess.run(["ping","google.com", "-c", "1" ])

# capturer les sorties:

res = subprocess.run(
        ["ls","-la"],
        capture_output=True,    # capture stdout et stderr
        text=True,              # string plutot que bytes 
        )

print(res.stdout) # resultat de la commande
print(res.stderr) # les erreurs
print(res.returncode) # code du return 

    # test inexistant commande:
inexistant_cmd = subprocess.run(
        ["ls", "tamer"],
        text=True,
        capture_output=True,
        )
print(f"test inexisant stdout = {inexistant_cmd.stdout}")
print(f"test inexisant stderr = {inexistant_cmd.stderr}")
print(f"test inexisant return code = {inexistant_cmd.returncode}")


print("# =======================================#")

# avoir ligne par ligne :
count = 0
for ligne in res.stdout.splitlines():       # splitline sinon ce serai char par char
    print(f" ligne {count} = {ligne}")
    count += 1


# ========================================== #
# PIPE 

p1 = subprocess.Popen(
        ["ls","-la"],
        stdout=subprocess.PIPE,
        text=True,
        )
print("test PIPE:")
#print(p1.stdout)

# =========================== # 
# COMMUNICATE 

# sert a utiliser les PIPES 

print("\ntest communicate")
p2 = subprocess.Popen(
        "ls ~/",
        shell=True,
        stdout=subprocess.PIPE,
        text=True,
        )
p3 = subprocess.Popen(
        ["grep","caca"],
        stdout=subprocess.PIPE,
        stdin=p2.stdout,
        text=True,
        )

p2.stdout.close()

output = p3.communicate()[0]
print(f"resultat de outuput communicate:\n{output}")

print("fin test communicate\n")

# ======================================== # 
# TIMEOUT 

# ejoute un compteur en seconds et stop avec subprocess.TimeoutExpired

try:
    ping = subprocess.run(
            ["ping","google.com","-c","10"],
            capture_output=True,
            text=True,
            timeout=3,
            )
except subprocess.TimeoutExpired:
    print("timeout de ping expired!")


