def Bisection(x):
    list_str, str_str = x.split()
    list_str = list_str[1:-1]
    t = [int(x) for x in list_str.split(",")]
    target = int(str_str)

    L = 0
    R = len(t) - 1

    while L<R:
        m = (L + R) // 2
        if t[m] >= target:
            R = m
        elif t[m] < target:
            L = m + 1
    if L < len(t) and t[L] == target:
        return f"{L}"
    else:
        return f"-1" 

print(Bisection(input()))