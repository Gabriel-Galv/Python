numeros = [4, 7, 10, 13, 15, 17, 20, 23, 24, 29]

for n in numeros:
    if n > 1:
        es_primo = True
        for i in range(2, n):
            if n % i == 0:
                es_primo = False
                break
        if es_primo:
            print(n, "es primo")