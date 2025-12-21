def Temperature_changes(x):
    temp = list(map(int, x[1:-1].split(",")))
    max = 0
    drop = 0

    for i in range(0, len(temp)):
        if temp[i] > max:
            max = temp[i]
        elif (max - temp[i]) > drop:
                drop = (max - temp[i])
    return drop

print(Temperature_changes(input()))