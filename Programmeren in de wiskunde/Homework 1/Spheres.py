def sphere(x):
    part = x.split()
    n = int(part[0])
    r = float(part[1])
    numerator = math.pi ** (n / 2)
    denomenator = math.factorial(int(n/2))
    volume = numerator / denomenator * (r**n)
    return f"{round(volume, 2)}"

import math
y = input()
print(sphere(y))