titulo = 'Cadastro de uma lista'
print(f'{titulo:^30}')

numeros = []
while True:
    n = int(input('Entre com um número ou zero para sair: '))
    if n == 0:
        break
    numeros.append(n)
print(numeros)
for item in numeros:
    print(item, end=', ')