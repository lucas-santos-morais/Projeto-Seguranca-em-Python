'''
Programa: Menu de Senhas
Autor: Lucas Santos Morais
Data: 26/11/2026

'''

import time
import os


while True:
    print(""" == Menu de Senhas ==

Escolha uma das opções abaixo:

    """)

    print("""
    1 - Gerar senha
    2 - Validar senha
    0 - Sair
    """)

    try:
        escolha = int(input("\nEscolha uma opção:"))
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
