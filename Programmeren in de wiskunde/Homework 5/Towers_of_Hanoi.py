def towers_of_hanoi(n):
    n = int(n)
    tower = {"A":list(range(n, 0, -1)), "B":[], "C":[]}
    moves = []
    lm = None

    if n % 2 == 1:
        order = [("A", "C"), ("A", "B"), ("B", "C")]
    else:
        order = [("A", "B"), ("A", "C"), ("B", "C")]

    total_moves = 2**n - 1

    def lm(x, y):
        if not tower[x]:
            tower[x].append(tower[y].pop())
            moves.append(y + x)
        elif not tower[y]:
            tower[y].append(tower[x].pop())
            moves.append(x + y)
        elif tower[x][-1] < tower[y][-1]:
            tower[y].append(tower[x].pop())
            moves.append(x + y)
        else:
            tower[x].append(tower[y].pop())
            moves.append(y + x)

    for i in range(total_moves):
        a, b = order[i % 3]
        lm(a, b)
    print(moves)

    return moves


        


towers_of_hanoi(input())