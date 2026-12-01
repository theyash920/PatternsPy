#Operators map to dunder methods: + is __add__, - is __sub__, * is __mul__, == is __eq__. For 2 * v, Python first tries int.__mul__, fails, then calls my __rmul__. That's why I define the reflected version."


class Vector:
    def __init__(self, *components):
        self.c = list(components)

    def __add__(self, other):
        return Vector(*(a + b for a, b in zip(self.c, other.c)))

    def __sub__(self, other):
        return Vector(*(a - b for a, b in zip(self.c, other.c)))

    def __mul__(self, k):                  # vector * scalar
        return Vector(*(a * k for a in self.c))

    __rmul__ = __mul__                     # scalar * vector

    def __eq__(self, other):
        return isinstance(other, Vector) and self.c == other.c

    def __len__(self):
        return len(self.c)

    def __getitem__(self, i):
        return self.c[i]

    def __iter__(self):
        return iter(self.c)

    def __repr__(self):
        return f"Vector{tuple(self.c)}"

v1, v2 = Vector(1, 2, 3), Vector(4, 5, 6)
print(v1 + v2)     # Vector(5, 7, 9)
print(v2 - v1)     # Vector(3, 3, 3)
print(v1 * 2)      # Vector(2, 4, 6)
print(2 * v1)      # Vector(2, 4, 6)
print(v1 == Vector(1, 2, 3))   # True