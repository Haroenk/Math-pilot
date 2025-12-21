def stone_age_calculator(x):
    part = x.split(".")
    number1 = len(part[0])
    number2 = len(part[1])
    additive = number1 + number2
    multiplicative = number1 * number2
    return f"{additive} {multiplicative}"

user_input = input()

print(stone_age_calculator(user_input))

