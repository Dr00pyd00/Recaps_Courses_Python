
# creer un deco qui mesure le temps d'execution #

from datetime import datetime
from time import sleep
from functools import wraps


def deco_chrono(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = datetime.now()
        print(f"chrono start = {start}")

        res = func(*args, **kwargs)

        end = datetime.now()
        print(f"chrono fin = {end}")

        total_time = end - start 
        print(f"total time = {total_time}")

        return res

    return wrapper



@deco_chrono
def test():
    print("salut")
    sleep(1)
    print("bye")

@deco_chrono
def test_return_num(num):
    return num


#test()
print(test_return_num(5))

print(test.__name__)




