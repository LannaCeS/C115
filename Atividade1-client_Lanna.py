from socket import *

servername = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.settimeout(10)

# Envia uma mensagem inicial para o servidor, apenas para que ele saiba o endereço do cliente
# e possa iniciar o envio das perguntas.
print("Conectando ao servidor...")
clientSocket.sendto("iniciar".encode('utf-8'), (servername, serverPort))

# Recebe a primeira pergunta do servidor
data1, serverAddress = clientSocket.recvfrom(1024)
print(data1.decode('utf-8'))

# Recebe a segunda pergunta do servidor
data2, serverAddress = clientSocket.recvfrom(1024)
print(data2.decode('utf-8'))

# Pede a resposta do usuário e a envia
answer1 = input("Sua resposta para a Questão 1: ")
clientSocket.sendto(answer1.encode('utf-8'), (servername, serverPort))

# Pede a resposta do usuário e a envia
answer2 = input("Sua resposta para a Questão 2: ")
clientSocket.sendto(answer2.encode('utf-8'), (servername, serverPort))

# Recebe o feedback do servidor
feedback, serverAddress = clientSocket.recvfrom(1024)
print(feedback.decode('utf-8'))

# Fecha o socket
clientSocket.close()