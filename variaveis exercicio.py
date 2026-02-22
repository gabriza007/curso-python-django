nome = input("digite seu nome completo:")
sobrenome = input("digite seu sobrenome:")
idade = int(input("digite sua idade:"))
altura = float(input("digite sua altura em metros:"))
nascimento = int(input("digite seu ano de nascimento:"))



print(f"Olá {nome} {sobrenome}, você tem {idade} anos, sua altura é {altura} metros e nasceu no ano de {nascimento}.")



maioridade = 18
if idade >= maioridade:
    print("Você é maior de idade.") 
else:
    print("Você é menor de idade.") 