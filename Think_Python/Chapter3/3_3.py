x = int(input("amount of squares"))
h = "+----" * x
v = "|    " * x

def twice(f):
    f()
    f()

def repeat(n, f):
    for _ in range(n):
        f()

def vert():
    print(v + "|")

def hor():
    print(h + "+")

def level():
    hor()
    twice(vert)

def levels():
    repeat(x, level)
    print(h + "+")

levels()