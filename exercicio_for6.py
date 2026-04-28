import random
lista_numeros = []
while len(lista_numeros) < 10:
    ns = random.randint(0,100)
    lista_numeros.append(ns)
print(lista_numeros)
print(min(lista_numeros))