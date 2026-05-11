

# Prendre une fonction en argument:
def creer_salutation(name: str):
    def salutation():
        print(f"Salut a toi {name}")
    return salutation


ma_salutation = creer_salutation(name="koko")
print(ma_salutation)

ma_salutation()

print()


# Creer un wrapper / decorateur:
def bonjour():
    print("bonjour")

def mon_deco(fonction):
    def wrapper():
        print("start")
        fonction()
        print("end")
    return wrapper

    # ici j'appele la function wrapper a la main
mon_deco(bonjour)()

print()


# Le mettre en decorateur python : plus besoin d'appeler :
@mon_deco
def aurevoir():
    print("au revoir")

aurevoir()
print()

# ===================================== # 
# Essais avec args / kwargs 
# ===================================== #


def mon_deco2(fonction):
    def wrapper(*args, **kwargs):
        print("debut")
        print(f" args recu: {args}  / kwargs recu: {kwargs}")
        fonction(*args, **kwargs)
        print("fin")
    return wrapper

@mon_deco2
def salut():
    print("SALUT")

salut()

@mon_deco2
def message(message:str):
    print(f"ton message => {message}")

message("mon message")







