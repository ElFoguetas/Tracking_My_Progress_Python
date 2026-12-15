# Es una solucion lenta pero funciona

def divisors(n):
    resultado = [] # Creo la lista donde guardare los resultados
    for i in range(1, n + 1): # recorro desde 1 a n+1 para que se incluya el dato original
        if n % i == 0: # si n % i es cero guardo en la lista
            resultado.append(i)
    return resultado

num_list = divisors(332583)
print(f"{len(num_list)}") 