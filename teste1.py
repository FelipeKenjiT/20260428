"""
LISTA
Caracteristicas
poderosa, flexivel, perfomatica, conjunto de comandos para manipulaçao completos
MUTAVEL: depois de criada, a lista permite acrescentar, retirar e modificar elementos
EXPANSIVEL: ela pode amentar o seu conjunto de dados a partir de outra lista
ACEITA TIPOS DIFERENTES DE DADOS
INDEXADA: cada elemento tem uma POSICAO dentro da lista
PERMITE DUPLICADOS
ORDENAVEIS --> a ordenacao natural so acontece se todos os elementos forem do mesmo tipo
"""

titulo = 'Listas'
print(f'{titulo:^30}')
minhaLista=['refri', 'agua', 'chocolate']
print(minhaLista)

#E se eu quisesse imprimir somente o refri?
#Entender como acessar cada elemento pelo indice
#TODA COLECAO INDEXADA COMECA NO ZERO
minhaLista=['refri', 'agua', 'chocolate', 'coxinha', 'arroz']
print(minhaLista)
print(f'primeiro elemento: {minhaLista[0]}')
print(f'tamanho da lista: {len(minhaLista)}')
minhaLista.append('peito de frango')
print(minhaLista)
minhaLista.pop((1))
print(minhaLista)