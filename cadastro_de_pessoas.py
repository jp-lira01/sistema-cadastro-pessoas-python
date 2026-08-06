pessoas = []  # Lista de todas as pessoas, com seus respectivos dicionarios

# Variavel que será usada para calcular a media de idade de todas as pessoas ao final do programa
soma_idade = 0

while True:
    # Dicionário de cada pessoa
    infos = {}

    # nome da pessoa
    infos["nome"] = str(input("Nome: "))

    # sexo da pessoa
    infos["sexo"] = str(input("Sexo: [M/F] ")).strip().upper()
    while infos["sexo"] not in ("M", "F"):
        infos["sexo"] = str(input("Digite apenas M ou F: ")).strip().upper()

    # idade da pessoa
    infos["idade"] = int(input("Idade: "))
    soma_idade += infos["idade"]

    # Guardando o dicionario de cada pessoa na lista
    pessoas.append(infos.copy())

    resp = str(input("Deseja continuar cadastrando? [S/N] ")).strip().lower()
    while resp not in ("s", "n"):
        resp = str(input("Digite apenas S ou N: ")).strip().lower()
    if resp == "n":
        break

print()
print("-=" * 30)

# Número de pessoas cadastradas
print(f"- Foram cadastradas {len(pessoas)} pessoas.")

# Média de idade do grupo
media_idade = soma_idade / len(pessoas)
print(f"- A média de idade do grupo é de: {media_idade:.1f} anos.")

# Lista com todas as mulheres
print("- As mulheres cadastradas foram: ", end="")
for pessoa in pessoas:
    if pessoa["sexo"] == "F":
        print(pessoa["nome"], end="; ")
print()

# Lista de pessoas com idade acima da media
print("- Pessoas que têm idade acima da média: ")
print()
for pessoa in pessoas:
    if pessoa["idade"] > media_idade:
        print(
            f"   Nome = {pessoa['nome']}; Sexo = {pessoa['sexo']}; Idade = {pessoa['idade']}."
        )
