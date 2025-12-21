def Doomsday(x):
    parts = x.split()
    century_anchor = 5 * (int(parts[2]) % 4) % 7 + 2
    return century_anchor
y = input()
print(Doomsday(y))