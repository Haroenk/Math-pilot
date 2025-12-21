def Pascal_Triangle(x):
    n, k = map(int, x.split())
    triangle = [[1]]
    for i in range(1, n):
        row = [1]
        for j in range(1,len(triangle[i-1])):
            row.append(triangle[i-1][j-1]+triangle[i-1][j])
        row.append(1)
        triangle.append(row)
    return f"{triangle[n-1][k-1]}"
print(Pascal_Triangle(input()))