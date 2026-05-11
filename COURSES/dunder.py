


class Point:
    """
    ceci est un point 
    """
    def __init__(self,x,y):
        self.x = x 
        self.y = y 

    def __str__(self):
        return f"Point({self.x},{self.y})"

    def __repr__(self):
        return f"Point(x={self.x},y={self.y})"
    
    def __add__(self, other):
        return Point(x=(self.x + other.x), y=(self.y + other.y))

    def __len__(self):
        return self.x + self.y

    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        return False




p = Point(34,54)

p2 = Point(10,20)

print(p)
print(repr(p))

p3 = p + p2
print(p3)
print(len(p3))

print(p == p3)
print(p3 == p3)

print()

print(p.__dict__)
print(p.__doc__)
print(__name__)


