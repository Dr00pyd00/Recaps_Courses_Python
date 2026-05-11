with open("test.txt", "w") as f:
    for i in range(100):
        f.write(f"ligne {i+1}\n")


with open("test.txt", "r") as file:
    data = file.readlines()

for line in data: 
    #print(line)
    pass


# gen: 
def gen_read_file(filename):
    with open(f"{filename}", "r") as f:
        for line in f:
            yield line

my_gen = gen_read_file("test.txt")

for element in my_gen:
    print(element)

