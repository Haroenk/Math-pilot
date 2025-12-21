def Prime_Sieve(input: str):
    n = int(input)
    numbers = list(range(n+1))
    numbers[0] = numbers[1] = False
    for i  in range(2, int(n**0.5) + 1):
        if numbers[i]:
            for j in range(i*2, n+1, i):
                numbers[j] = False
    primes = [i for i in range(2, n) if numbers[i]]
    return primes


