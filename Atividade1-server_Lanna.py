from socket import *
PortaServidor = 12000

SocketServidor = socket(AF_INET, SOCK_DGRAM)
SocketServidor.bind(('', PortaServidor))
SocketServidor.settimeout(1000)

print("Servidor pronto!")

while 1:
    # Recebe a mensagem inicial do cliente para estabelecer o endereço
    palavra, EnderecoCliente = SocketServidor.recvfrom(1024)

    questao1 = """Qual é a composição química da água?
                a- H2O
                b- O2H
                c- H2O2
                d- HO2"""
    questao2 = """Quantas estrelas há na bandeira do Brasil?
                a- 25
                b- 28
                c- 27
                d- 21"""

    correct1 = 'a'
    correct2 = 'c'

    # Envia a primeira pergunta
    SocketServidor.sendto(questao1.encode('utf-8'), EnderecoCliente)

    # Envia a segunda pergunta
    SocketServidor.sendto(questao2.encode('utf-8'), EnderecoCliente)

    # Espera a resposta da primeira pergunta
    ans1, EnderecoCliente = SocketServidor.recvfrom(1024)
    print(f"Resposta 1 recebida: {ans1.decode('utf-8')}")

    # Espera a resposta da segunda pergunta
    ans2, EnderecoCliente = SocketServidor.recvfrom(1024)
    print(f"Resposta 2 recebida: {ans2.decode('utf-8')}")

    ans1_decoded = ans1.decode('utf-8').strip().lower()
    ans2_decoded = ans2.decode('utf-8').strip().lower()

    feedback = ""
    acertos = 0

    if ans1_decoded == correct1:
        acertos += 1

    if ans2_decoded == correct2:
        acertos += 1
    
    if acertos == 2:
        feedback = "Todas as respostas estão corretas!"
    elif acertos == 1:
        if ans1_decoded == correct1:
            feedback = f"A resposta da Questão 1 está correta! A resposta da Questão 2 está incorreta, a resposta correta é: {correct2}."
        else:
            feedback = f"A resposta da Questão 2 está correta! A resposta da Questão 1 está incorreta, a resposta correta é: {correct1}."
    else:
        feedback = f"Ambas as respostas estão incorretas! A resposta da Questão 1 é: {correct1}. A resposta da Questão 2 é: {correct2}."

    # Envia o feedback para o cliente
    SocketServidor.sendto(feedback.encode('utf-8'), EnderecoCliente)

# O socket é fechado
SocketServidor.close()