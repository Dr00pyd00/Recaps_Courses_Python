import subprocess

print("test 1  sans pipte")
p1 = subprocess.Popen(
        ["whoami"],
        text=True,
        )
print(f" p1.stdout =>\n{p1.stdout}")
# ca sort None puis la sortie.



print("test 2 stdout PIPE")
p2 = subprocess.Popen(
        ["whoami"],
        stdout=subprocess.PIPE,
        text=True
        )
print(f" p2.stdout =>\n{p2.stdout}") # c'est un buffer
if p2.stdout:
    for line in p2.stdout:
        print(line)



