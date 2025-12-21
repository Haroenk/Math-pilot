def Leap_years(p):
    x = int(p)
    y = (x % 4 == 2)
    return y

z = input()
print(Leap_years(z))