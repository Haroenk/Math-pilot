def In_or_Out(x):
    parts = x.split()
    N_yc = float(parts[0])
    O_yc = float(parts[1])

    print(N_yc, O_yc) #checks your cow

    N1 = 52 + 4/60 + 52/3600
    O1 = 5 + 9/60 + 49/3600
    N2 = 52 + 5/60 + 28/3600
    O2 = 5 + 11/60 + 5/3600

    print(N1, O1) # checks the farm
    print(N2, O2) # - 

    if N1 < N_yc < N2:
        if O1 < O_yc < O2:
            cow = "inside"
        else:
            cow = "outside"
    else:
        cow = "outside"

    print(cow) # check the final answer

    return cow
    
In_or_Out(input())


    