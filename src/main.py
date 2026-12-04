'''
Programa: Menu de Senhas
Autor: Lucas Santos Morais
Data: 26/11/2026

'''

import os
import time
import password_generator
import password_validator


def executar_opcao(escolha):
    os.system("cls")
    if escolha == 1:
        password_generator.main()
    elif escolha == 2:
        password_validator.main()


def perguntar_voltar_menu():
    while True:
        resposta = input("\nDeseja voltar ao menu principal? (S/N): ").strip().upper()

        if resposta in ("S", "N"):
            return resposta == "S"

        print("Erro: digite apenas S ou N.")
        time.sleep(2)
        os.system("cls")


def sair():
    print("Saindo do programa...")
    time.sleep(2)
    os.system("cls")


def main():
    while True:
        print(""" == Menu de Senhas ==

Escolha uma das opções abaixo:

    1 - Gerar senha
    2 - Validar senha
    0 - Sair
    """)

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Erro: Digite apenas números inteiros.")
            time.sleep(2)
            os.system("cls")
            continue

        if escolha not in (0, 1, 2):
            print("Erro: Opção inválida. Digite apenas as opções do menu.")
            time.sleep(2)
            os.system("cls")
            continue

        if escolha == 0:
            sair()
            break

        executar_opcao(escolha)

        if not perguntar_voltar_menu():
            sair()
            break

        os.system("cls")


if __name__ == "__main__":
    main()
