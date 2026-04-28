nomes = []
idades =[]
for n in range(10):
    nome = input("Informe um nome: ")
    nomes.append(nome)
    idade = int(input(f"Informe a idade de {nome} : "))
    idades.append(idade)
for i in range(10):
    if idades[i] >= 18:
        print(nomes[i])