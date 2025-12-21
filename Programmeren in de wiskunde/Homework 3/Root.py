def Root(y):
    a, e = y.split()
    a = int(a)
    e = float(e)
    x = a
    for _ in range(100):
        if abs(x**2 - a) <= e:
            break
        else: 
            x = 1 / 2 * (x + a/x)
    return x


print(Root(input()))