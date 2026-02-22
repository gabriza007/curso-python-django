import sys
import time
import os
import random


lista_de_compras = []


def adicionar_item():
    item = input("Digite o nome do item que deseja adicionar à lista de compras: ")
    lista_de_compras.append(item)
    print(f"{item} foi adicionado à lista de compras.")
    time.sleep(1)
    os.system("cls")
    menu()
def remover_item():
    item = input("digite o nome do item que deseja remover da lista de compras:")
    if item in lista_de_compras:
        lista_de_compras.remove(item)
        print(f"{item} foi removido da lista de compras.")
    else:
        print(f"item {item} não encontrado na lista de compras.")
    time.sleep(1)
    os.system("cls")
    menu()

def listar_itens():
    if not lista_de_compras:
        print("A lista de compras está vazia.")
    else:
        print("Itens na lista de compras:")
        for item in lista_de_compras:
            print(f"- {item}")
    time.sleep(4)
    os.system("cls")
    menu()


def menu():
    print("Menu:")
    print("1. Adicionar item")
    print("2. Remover item")
    print("3. Listar itens")
    print("4. Sair")
    escolha = input("Digite o número da opção desejada: ")
    if escolha == "1":
        adicionar_item()
    elif escolha == "2":
        remover_item()
    elif escolha == "3":
        listar_itens()
    elif escolha == "4":
        print("Saindo do programa...")
        sys.exit()
    else:
        print("Opção inválida. Tente novamente.")
        time.sleep(1)
        os.system("cls")
        menu()
        
menu()
