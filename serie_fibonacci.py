def _fibonacci_iterativo__(n):
    a, b = 0, 1
    serie= []
    print("inicio de la ejecucion")
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
        
    print("fin de la ejecucion")
    return serie






print("hola papa")

print("calculando el siguiente numero de la serie\n")
print(_fibonacci_iterativo__(1000))
print("==========================================\n")
print("calculando el siguiente numero de la serie\n")

print("ejecucion terminada")
