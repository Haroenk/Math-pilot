def secret_messages(inp):
    at, bt, ct = inp.split()
    result = ''

    for i in range(0, len(ct)):
        co = ord(ct[i]) - ord('a')
        bo = ord(bt[i % len(bt)]) - ord('a')

        print(co, bo)

        if at == "encode":
           com = (co + bo) % 26
        elif at == "decode":
           com = (co - bo) % 26

        result += chr(com + ord('a'))
    return f"{result}"
     

    

print(secret_messages(input()))