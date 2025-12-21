def Roman_Numerals(inp):
    p, x = inp.split()
    if p == "roman2int":
        y = 0
        i = 0
        dc = {"CM": 900, "CD": 400, "XC": 90, "XL": 40, "IX": 9, "IV": 4}
        sc = {"M": 1000, "D": 500, "C": 100, "L": 50, "X": 10, "V": 5, "I": 1}
        while i < len(x):
            if x[i:i+2] in dc:
                y +=  dc[x[i:i+2]]
                i += 2
            else:
                y +=  sc[x[i]]
                i += 1
        return y
    if p == "int2romman":
         x = int(x)
         roman = ""
         pairs = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
         for value, symbol in pairs:
             count = x // value
             roman += symbol * count
             x -= count * value
         return roman
              
            

print(Roman_Numerals(input()))

                    
