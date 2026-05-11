import subprocess


p1 = subprocess.Popen(
        ["cat"],
        text=True,
        stdin=subprocess.PIPE,
        )

p1.communicate(
        input="HELLO\n"
        )
