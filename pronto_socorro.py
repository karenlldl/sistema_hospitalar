import math
import random
from datetime import datetime

senha = 127
opcao = 1 #qualquer valor menos o 6

while opcao != 6:
    print('''Pronto atendimento - Hospital Cura Certa
        1) Retirada de senha
        2) Triagem
        3) Cadastro paciente
        4) Consulta médica
        5) Atendimento
        6) Sair
    ''')
    opcao = int(input("Opcao: "))
    if opcao == 1:
        tempo = int(random.random() * 60)
        print(f"Sua senha é {senha} e o tempo estimado de espera é {tempo}min")
        senha = senha + 1
    elif opcao == 2:
        sintomas = input("Sintomas: ")
        temperatura = float(input("Temperatura: "))
        pressao = input("Pressão: ")
        peso = int(input("Peso: "))
        alergia = input("Alergias: ")
        aux = input("Prioridade (S/N): ")
        if aux == 's' or aux == 'S':
            prioridade = True
    elif opcao == 3:
        nome = input("Nome completo: ")
        tel = input("Telefone: ")
        end = input("Endereço: ")
        cpf = int(input("CPF: "))
        convenio = input("Convênio: ")
        print(f"Data e hora de atendimento: {datetime.now()}")
    elif opcao == 4 or opcao == 5:
        print("Consulta ou atendimento de medicação: ")
    elif opcao == 6:
        print("Espero que tenha sido bem atendido! Até logo.")