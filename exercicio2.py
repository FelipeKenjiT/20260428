lista_inicial = []
while len(lista_inicial) != 10:
    n = int(input('Informe números'))
    lista_inicial.append(n)
lista_pares = []
soma_pares = 0
for par in lista_inicial:
    if par % 2 == 0:
        lista_pares.append(par)
for parsomar in lista_pares:
    soma_pares += parsomar
soma = 0
for numero in lista_inicial:
    soma += numero
media_aritmetica = soma / len(lista_inicial)
print(f'A média aritmética dos números é de {media_aritmetica}')
print(f'A soma dos números pares resulta em: {soma_pares}')
