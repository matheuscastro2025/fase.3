import random 
numero_secreto = random.randint(10, 100) 

tentativas = 0
max_tentativas = 10 # Limite de tentativas para tornar o jogo desafiador

print(f"O número secreto foi gerado. Ele está entre 10 e 100. Você tem {max_tentativas} tentativas.")

# Loop principal do jogo
while tentativas < max_tentativas:
    print(f"\nTentativa {tentativas + 1} de {max_tentativas}")
    
    # Bloco para tratamento de erros e conversão de input
    try:
        chute_str = input("Digite o seu chute (um número entre 10 e 100): ")
        chute = int(chute_str)
        
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")
        # Se a conversão falhar, voltamos para o início do loop
        continue 
    
    # 2. Configurar uma estrutura de decisão para limitar o input
    # Não permite o jogo continuar caso o usuário digite um valor abaixo de 10 ou acima de 100
    if chute < 10 or chute > 100:
        print("VALOR INVÁLIDO! Você deve chutar um número entre 10 e 100.")
        # Implementa o 'continue' para recomeçar o loop (pedir novo chute)
        continue 

    # Lógica do jogo
    acertou = chute == numero_secreto
    chute_maior = chute > numero_secreto
    
    if acertou:
        print(f"Parabéns! Você ACERTOU o número secreto ({numero_secreto}) em {tentativas + 1} tentativas!")
        break # Sai do loop
    elif chute_maior:
        print("Seu chute foi muito ALTO.")
    else: # chute_menor
        print("Seu chute foi muito BAIXO.")
        
    # Incrementa o contador de tentativas APENAS se o chute foi válido (entre 10 e 100