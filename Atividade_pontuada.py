
import os
import time
from dataclasses import dataclass

QTD_AVIOES = 4
LIMITE_RESERVAS = 20

lista_avioes = []
lista_assentos = []
lista_reservas = []

@dataclass
class Reserva:
    numero_aviao: str
    nome_passageiro: str

def registrar_avioes():
    lista_avioes.clear()
    print("\n--- REGISTRO DOS AVIÕES ---")
    for i in range(QTD_AVIOES):
        numero = input(f"Informe o número do avião {i+1}: ")
        lista_avioes.append(numero)
    print("Aviões registrados com sucesso!\n")

def registrar_assentos():
    if not lista_avioes:
        print("\nPrimeiro registre os aviões (opção 1)!\n")
        return

    lista_assentos.clear()
    print("\n--- REGISTRO DE ASSENTOS ---")
    for i in range(QTD_AVIOES):
        qtd = int(input(f"Quantidade de assentos do avião {lista_avioes[i]}: "))
        lista_assentos.append(qtd)

    print("Assentos registrados com sucesso!\n")

def reservar_passagem():
    print("\n--- RESERVA DE PASSAGEM ---")

    if not lista_avioes or not lista_assentos:
        print("Antes registre aviões e assentos! (opções 1 e 2)\n")
        return

    if len(lista_reservas) >= LIMITE_RESERVAS:
        print("Limite máximo de 20 reservas atingido!\n")
        return

    numero = input("Digite o número do avião: ")

    if numero not in lista_avioes:
        print("Este avião não existe!\n")
        return

    indice = lista_avioes.index(numero)

    if lista_assentos[indice] == 0:
        print("Não há assentos disponíveis para este avião!\n")
        return

    nome = input("Digite o nome do passageiro: ")

    reserva = Reserva(numero_aviao=numero, nome_passageiro=nome)
    lista_reservas.append(reserva)

    lista_assentos[indice] -= 1

    print("Reserva realizada com sucesso!\n")

def consulta_por_aviao():
    print("\n--- CONSULTA POR AVIÃO ---")
    numero = input("Informe o número do avião: ")

    if numero not in lista_avioes:
        print("Este avião não existe!\n")
        return

    achou = False
    print(f"\nReservas para o avião {numero}:")
    for reserva in lista_reservas:
        if reserva.numero_aviao == numero:
            print(f"- {reserva.nome_passageiro}")
            achou = True

    if not achou:
        print("Não há reservas realizadas para este avião!\n")
    else:
        print()

def consulta_por_passageiro():
    print("\n--- CONSULTA POR PASSAGEIRO ---")
    nome = input("Informe o nome do passageiro: ")

    achou = False
    print(f"\nReservas encontradas para {nome}:")
    for reserva in lista_reservas:
        if reserva.nome_passageiro.lower() == nome.lower():
            print(f"- Avião: {reserva.numero_aviao}")
            achou = True

    if not achou:
        print("Não há reservas realizadas para este passageiro!\n")
    else:
        print()

while True:
    print("============== Sweet Flight ==============")
    print("(1) Registrar Número dos Aviões")
    print("(2) Registrar Assentos dos Aviões")
    print("(3) Reservar Passagem Aérea")
    print("(4) Realizar Consulta Por Avião")
    print("(5) Realizar Consulta Por Passageiro")
    print("(6) Encerrar Sistema")

    try:
        opcao = input("\nEscolha uma opção: ")
    except ValueError:
        print("\nEntrada inválida. Digite um número.")
        time.sleep(2)
        os.system("cls || clear")
        continue

    if opcao == "1":
        registrar_avioes()
    elif opcao == "2":
        registrar_assentos()
    elif opcao == "3":
        reservar_passagem()
    elif opcao == "4":
        consulta_por_aviao()
    elif opcao == "5":
        consulta_por_passageiro()
    elif opcao == "6":
        print("Encerrando sistema.")
        break
    else:
        print("Opção inválida! Tente novamente.\n")

