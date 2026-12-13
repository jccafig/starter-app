def fibonacci_iterativo(n):
    a, b = 0, 1
    serie= []
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
        return serie

print(fibonacci_iterativo(1000))
print("ejecucion terminada")
