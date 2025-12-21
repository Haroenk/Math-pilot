def exercise(x):
    n = len(x)
    s = " " * (70 - n)
    return f"{s}{x}"

y = input("input")
print(exercise(y))
z = len(exercise(y))
print(z)