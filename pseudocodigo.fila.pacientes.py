INÍCIO

    // Criar fila vazia
    fila ← lista vazia

    // 1. Inserir 3 pacientes na fila
    PARA i de 1 até 3 FAÇA
        ESCREVA "Digite o nome do paciente ", i, ": "
        nome ← LER()

        ESCREVA "Digite o CPF do paciente ", i, ": "
        cpf ← LER()

        paciente ← (nome, cpf)
        ENFILEIRAR paciente na fila
    FIM PARA

    // 2. Remover o primeiro paciente da fila
    ESCREVA "Atendendo o primeiro paciente..."
    atendido ← DESENFILEIRAR(fila)

    ESCREVA "Paciente atendido: ", atendido.nome, " | CPF: ", atendido.cpf

    // 3. Mostrar quem ainda está na fila
    ESCREVA "Pacientes restantes na fila:"

    SE fila está vazia ENTÃO
        ESCREVA "Nenhum paciente aguardando."
    SENÃO
        PARA cada paciente em fila FAÇA
            ESCREVA paciente.nome, " | CPF: ", paciente.cpf
        FIM PARA
    FIM SE

FIM
