import random
lista_numeros = []
while len(lista_numeros) != 20:
    ns = random.randint(1, 50)
    lista_numeros.append(ns)
somatoria = 0
for num_somar in lista_numeros:
    somatoria += num_somar
maior_num = max(lista_numeros)
menor_num = min(lista_numeros)
print(lista_numeros)
print(somatoria)
print(maior_num)
print(menor_num)