import random
lista_numeros = []
while len(lista_numeros) < 20:
    ns = random.randint(1, 50)
    lista_numeros.append(ns)
print(lista_numeros, end=' ')