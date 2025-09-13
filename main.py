# aprendendo inputs e variaveis (projeto de referência)
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
peso = float(input("Digite seu peso: "))

print(nome)
print(type(idade))
print(type(peso))

# mechendo com operadores 
soma = 1 + 1
multiplicacao = 4 * 4
divisao = 30 / 3
potencia = 7 ** 2

print("soma", soma)
print("multiplicação", multiplicacao)
print("divisão", divisao)
print("potencia", potencia)

# aprendendo  condicionais 
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print("Você é maior de idade!")
else:
    print("Você é menor de idade!")

# exemplo com salário (inventados)
salario = float(input("digite seu salário:"))

if salario <= 3000:
    print("você é um programador júnior")
elif salario > 3000 and salario <= 6500:
    print("você é um programador pleno")
elif salario > 6000 and salario <= 14000:
    print("você é um programador sênior")
else:
    print("gerente de projetos")

# aprendendo listas    
lista_numeros = [1, 2, 3, 4, 5]
print(lista_numeros[0])
print(lista_numeros[1])
print(lista_numeros[2])
print(lista_numeros[3])
print(lista_numeros[4])

# aprendendo loops
notas = []

for x in range(5):
    codigo_aluno = input("CD: ")
    nota = float(input("Nota: "))
    resultado = [codigo_aluno, nota]
    notas.append(resultado)