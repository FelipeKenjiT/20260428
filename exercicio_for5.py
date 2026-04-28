import math
lista_numeros = []
while len(lista_numeros) < 15:
    numero = int(input("Informe um número"))
    raiznumero = math.isqrt(numero)
    lista_numeros.append(raiznumero)
print(lista_numeros)