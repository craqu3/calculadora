'''
    Programmer.: (C) craqu3
    Date.......: 17/02/25
    Observation: mini-calculator
'''
import os
import time
import platform


def limparEcra():
    sistema = platform.system()
    if sistema == "Windows":
        time.sleep(2.5)
        os.system('cls')
    else:
        time.sleep(2.5)
        os.system('clear')

def apresentarMenu():
    print("====MENU====\nA - Adição\nS - Subtração\nM - Multiplicação\nD - Divisão\nT - Terminar\n")


def Receberopcao():
    opcao = input("Introduza uma opção válida [A, S, M, D, T]:")
    return opcao.upper()


def DevolverOperando(textoInput):
    try:
        numero = int(input(textoInput))
    except:
        print("Valor inválido")
    return numero

def adicao(operandoA,operandoB):
    return operandoA + operandoB

def subtracao(operandoA,operandoB):
    return operandoA - operandoB

def multiplicacao(operandoA,operandoB):
    return operandoA * operandoB

def divisao(operandoA,operandoB):
    return operandoA / operandoB

def analisarOpcaoMenu(opcao):
        #Adição
    if opcao in ["A","S","M","D"]:
        operandoA = float(input("Introduza o 1º Operando:\n"))
        operandoB = float(input("Introduza o 2º Operando:\n"))
    
    if(opcao == "A"):
        #Subtração
        resultado = adicao(operandoA, operandoB)
        print(f"{operandoA} + {operandoB} = {resultado}")    
    elif (opcao == "S"):
        #Multiplicação
        resultado = subtracao(operandoA, operandoB)
        print(f"{operandoA} - {operandoB} = {resultado}")    
        print("Subtração")
    elif(opcao == "M"):
        #Divisão
        resultado = multiplicacao(operandoA, operandoB)
        print(f"{operandoA} x {operandoB} = {resultado}")   
        print("Multiplicação")
    elif(opcao == "D"):
        resultado = divisao(operandoA, operandoB)
        print(f"{operandoA} : {operandoB} = {resultado}")   
        print("Divisão")

    elif(opcao == "T"):
        print("Programa a terminar")
        print("A terminar")
        exit()
    else:
        print("Opção Inválida")



opcao = "X"
while(opcao != "T"):
    apresentarMenu()
    opcao = Receberopcao()
    analisarOpcaoMenu(opcao)
    limparEcra()
