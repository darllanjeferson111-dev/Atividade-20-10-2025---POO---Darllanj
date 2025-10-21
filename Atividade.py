#Questão 1
lista_de_numeros = [10,20,30,40,50]
print(f"Lista Crirada: {lista_de_numeros}")

#Questão 2
primeiro_elemento = lista_de_numeros[0]
ultimo_elemento = lista_de_numeros[-1]
elemento_do_meio = lista_de_numeros[2]

print(f"Primeiro elemento (índice 0): {primeiro_elemento}")
print(f"Segundo elemento (índice -1): {ultimo_elemento}")
print(f"Primeiro elemento (índice 2): {elemento_do_meio}")

#Questão 3
lista_de_numeros[2] = 99
print(f"Lista após modificação: {lista_de_numeros}")

#Questão 4
novo_numero = int(input("Digite um número para adcionar à lista: "))

lista_de_numeros.append(novo_numero)
print(f"Número adicionado: {novo_numero}")
print(f"Lista atualizada após a adição: {lista_de_numeros}")

#Questão 5 
del lista_de_numeros[0]

print("O primeiro elemento foi removido (del lista_de_numeros[0])")
print(f"Lista atualizada após remoção: {lista_de_numeros}")