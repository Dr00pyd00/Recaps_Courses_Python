import subprocess 



p1 = subprocess.Popen(
        ["ls","-la"],
        text=True,
        stdout=subprocess.PIPE,
        )


p2 = subprocess.Popen(
        ["grep","course"],
        stdin=p1.stdout,
        text=True,
        stdout=subprocess.PIPE,
        )

p1.stdout.close()


for line in p2.stdout:
    print(line, end='')

