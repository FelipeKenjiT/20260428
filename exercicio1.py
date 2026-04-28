lista_inicial = []
while len(lista_inicial) != 10:
    n = int(input('Informe números'))
    lista_inicial.append(n)
lista_par = []
lista_impar = []
for numero in lista_inicial:
    if numero % 2 == 0:
        lista_par.append(numero)
    elif numero % 2 != 0:
        lista_impar.append(numero)
for par in lista_par:
    print(f'Os números pares são: {par}')
for impar in lista_impar:
    print(f'Os números impares são: {impar}')