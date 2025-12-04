# Sistema de cadrostro de nome e criação de senha com verificação de critérios de segurança 

def cadastrar_usuario():
    nome = input("Digite seu nome: ")

    while True:
        senha = input("Crie uma senha (mínimo 8 caracteres, incluindo letras maiúsculas, minúsculas e números): ")

        if len(senha) < 8:
            print("Senha muito curta! Deve ter pelo menos 8 caracteres.")
            continue
        if not any(c.islower() for c in senha):
            print("Senha deve conter pelo menos uma letra minúscula.")
            continue
        if not any(c.isupper() for c in senha):
            print("Senha deve conter pelo menos uma letra maiúscula.")
            continue
        if not any(c.isdigit() for c in senha):
            print("Senha deve conter pelo menos um número.")
            continue

        print(f"Usuário {nome} cadastrado com sucesso!")
        break   

cadastrar_usuario() 
# Fim do código


