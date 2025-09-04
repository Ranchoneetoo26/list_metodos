nome = input('Digite o nome do primeiro aluno: ')
nota1 = int(input('Digite o valor da primeira nota: '))
nota2 = int(input('Digite o valor da segunda nota: '))
Resultado = (nota1 + nota2) / 2

if Resultado >= 7:
    print(f'O aluno {nome} Esta aprovado {int(Resultado)}')
else:
    print(f'O aluno {nome } Esta Reprovado {int(Resultado)}')