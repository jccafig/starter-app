def fibonacci_iterativo(n):
    a, b = 0, 1
    serie= []
    print("inicio de la ejecucion")
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
        
    print("fin de la ejecucion")
    return serie






print("hola papa")
print("hola jc")

print("calculando el siguiente numero de la serie\n")
print(fibonacci_iterativo(1000))
print("==========================================\n")
print("calculando el siguiente numero de la serie\n")

print("ejecucion terminada")
