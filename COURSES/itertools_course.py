
# itertools sert a iterer 

# ============ combinaisons ============ #
from itertools import combinations

couleurs = ["rouge","vert","jaune"]
paires = combinations(couleurs,2)

for pair in paires:
    print(pair)


# ============== chain ================== #
from itertools import chain 

l1 = [1,2,3]
l2 = [4,5,6]
l3 = [7,8,9]

chained = chain(l1,l2,l3)

print(chained)

print(list(chained))

for i in chained:
    print(i)


# ============== product =========== #
from itertools import product 

letters = ["a","b","c"]
nums = ["1","2"]

for combo in product(letters, nums):
    print(combo)
