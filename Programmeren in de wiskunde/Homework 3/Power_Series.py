def Power_Series(inp):
    import math
    z, n, m = inp.split()
    z = float(z)
    n = int(n)
    m = int(m)
    x = sum(k*z**k for k in range(n, m+1))
    print(x)
    s = "{:.3E}".format(x)
    print(s)
    #if 0 < abs(x) < 1:
        #log = int(math.log10(x))
       # a = 
   # else


Power_Series(input())
