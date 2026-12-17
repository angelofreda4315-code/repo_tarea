def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def promedio(numeros):
    return sum(numeros) / len(numeros)

if __name__ == "__main__":
    numeros = [157, 236, 39]
    print("Suma:", suma(4, 5))
    print("Resta:", resta(9, 3))
    print("Promedio:", promedio(numeros))