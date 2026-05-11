
from collections import Counter

# collections est une lib native pour trier des data


# ========================================== #
# ========== COUNTER ======================= #
# ========================================== #

mots = ["chat","chien","chat","oiseau","chat","chien"]

# prend une liste et peux compter:
compte = Counter(mots)

print(compte)
# va sortir : Counter({'chat': 3, 'chien':3,'oiseau':1})

print(compte["chat"])
# sort 3 car c'est le compte pour chat


# ========== METHODS ========== #

# most_commons()

print(compte.most_common(2))  # sort seulement les plus nombreux






# ========================================== #
# ========== DEFAULTDICT =================== #
# ========================================== #
print()
print("defaultdict:\n")
from collections import defaultdict 

mon_dict = {
        "nom":"koko",
        "age":32,
        "taille":156,
        }




animaux = [("ferme", "vache"), ("forêt", "loup"), ("ferme", "poule"), ("forêt", "renard")]

groupes = defaultdict(list)
for lieu, animal in animaux:
    groupes[lieu].append(animal)

print(groupes)


mot = "anticonstititionnellement"
d = defaultdict(int)
for letter in mot:
    d[letter] += 1

print(d)


# ========================================== #
# ========== NAMETUPLE =================== #
# ========================================== #
from collections import namedtuple

point_sans_name = (2,4)
print(f" point_sans_name = {point_sans_name[0]},{point_sans_name[1]}")

# nommage:
Point = namedtuple("Point_nomme", ["x","y"])

p = Point(3434,546)
print(p.x)
print(p.y)


