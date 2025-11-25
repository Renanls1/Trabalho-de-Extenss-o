import datetime


# BANCO DE DADOS (em memória)

pacientes = []
medicos = []
exames = []
agendamentos = []
historico = []   # Cada item: {"paciente": nome, "data": date, "descricao": texto}


# FUNÇÕES AUXILIARES

def input_int(msg):
    """Garante que o usuário digite um número inteiro."""
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("Digite um número válido.")


def escolher_item(lista, titulo):
    """Mostra uma lista enumerada e permite escolher um item."""
    if not lista:
        print(f"Nenhum {titulo} cadastrado.")
        return None

    print(f"\n=== Escolher {titulo} ===")
    for i, item in enumerate(lista, start=1):
        print(f"{i}. {item['nome']}")

    idx = input_int("Escolha pelo número: ") - 1
    if 0 <= idx < len(lista):
        return lista[idx]
    else:
        print("Opção inválida.")
        return None


# CADASTRO

def cadastrar_paciente():
    print("\n=== Cadastro de Paciente ===")
    nome = input("Nome: ").strip()
    idade = input_int("Idade: ")
    telefone = input("Telefone: ")
    email = input("E-mail: ")

    pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
    print("Paciente cadastrado com sucesso!")


def cadastrar_medico():
    print("\n=== Cadastro de Médico ===")
    nome = input("Nome do médico: ").strip()
    especialidade = input("Especialidade: ").strip()
    crm = input("CRM: ").strip()

    medicos.append({"nome": nome, "especialidade": especialidade})
    print("Médico cadastrado com sucesso!")


def cadastrar_exame():
    print("\n=== Cadastro de Exame ===")
    nome = input("Nome do exame: ").strip()
    descricao = input("Descrição: ").strip()

    exames.append({"nome": nome, "descricao": descricao})
    print("Exame cadastrado com sucesso!")


# AGENDAMENTOS

def agendar():
    print("\n=== Agendamento ===")

    paciente = escolher_item(pacientes, "paciente")
    if not paciente: return

    print("\n1. Consulta\n2. Exame")
    tipo = input("Tipo de agendamento: ")

    if tipo == "1":
        medico = escolher_item(medicos, "médico")
        if not medico: return
        item = medico["nome"]
        tipo_ag = "Consulta"

    elif tipo == "2":
        exame = escolher_item(exames, "exame")
        if not exame: return
        item = exame["nome"]
        tipo_ag = "Exame"

    else:
        print("Opção inválida.")
        return

    data = input("Data (DD-MM-YYYY): ")
    hora = input("Horário (HH:MM): ")

    # verificar conflito de horário
    for a in agendamentos:
        if a["data"] == data and a["hora"] == hora:
            print("Este horário já está ocupado.")
            return

    agendamentos.append({
        "paciente": paciente["nome"],
        "tipo": tipo_ag,
        "item": item,
        "data": data,
        "hora": hora
    })

    print("Agendamento realizado com sucesso!")


# HISTÓRICO

def registrar_atendimento():
    print("\n=== Registrar Atendimento ===")

    paciente = escolher_item(pacientes, "paciente")
    if not paciente:
        return

    descricao = input("Descrição do atendimento: ")
    data = datetime.date.today()

    historico.append({
        "paciente": paciente["nome"],
        "data": data,
        "descricao": descricao
    })

    print("Atendimento registrado!")


def ver_historico():
    print("\n=== Histórico por Paciente ===")
    paciente = escolher_item(pacientes, "paciente")
    if not paciente:
        return

    print(f"\nHistórico de {paciente['nome']}:")
    registros = [h for h in historico if h["paciente"] == paciente["nome"]]

    if not registros:
        print("Nenhum registro encontrado.")
        return

    for h in registros:
        print(f"- {h['data']} : {h['descricao']}")


# RELATÓRIOS

def relatorio_mensal():
    print("\n=== Relatório Mensal ===")

    ano = input_int("Ano (DD): ")
    mes = input_int("Mês (1-12): ")

    print(f"\n=== RELATÓRIO {mes:02}/{ano} ===")

    # Agendamentos do mês
    print("\nAgendamentos:")
    for a in agendamentos:
        a_ano, a_mes, _ = map(int, a["data"].split("-"))
        if a_ano == ano and a_mes == mes:
            print(f"- {a['data']} {a['hora']} | {a['tipo']} | {a['paciente']} | {a['item']}")

    print("\nAtendimentos:")
    for h in historico:
        if h["data"].year == ano and h["data"].month == mes:
            print(f"- {h['data']} | {h['paciente']} : {h['descricao']}")


# LISTAGENS

def listar_pacientes():
    print("\n=== Lista de Pacientes ===")
    for p in pacientes:
        print(f"{p['nome']} | {p['idade']} anos | Tel: {p['telefone']}")


def listar_medicos():
    print("\n=== Lista de Médicos ===")
    for m in medicos:
        print(f"{m['nome']} | {m['especialidade']}")


def listar_exames():
    print("\n=== Lista de Exames ===")
    for e in exames:
        print(f"{e['nome']} — {e['descricao']}")


# MENU PRINCIPAL

def menu():
    while True:
        print("\n=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Cadastrar médico")
        print("3. Cadastrar exame")
        print("4. Agendar consulta/exame")
        print("5. Registrar atendimento")
        print("6. Ver histórico por paciente")
        print("7. Relatório mensal")
        print("8. Listar pacientes")
        print("9. Listar médicos")
        print("10. Listar exames")
        print("0. Sair")

        op = input("Escolha: ")

        if op == "1": cadastrar_paciente()
        elif op == "2": cadastrar_medico()
        elif op == "3": cadastrar_exame()
        elif op == "4": agendar()
        elif op == "5": registrar_atendimento()
        elif op == "6": ver_historico()
        elif op == "7": relatorio_mensal()
        elif op == "8": listar_pacientes()
        elif op == "9": listar_medicos()
        elif op == "10": listar_exames()
        elif op == "0":
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida.")


# Iniciar sistema
menu()
