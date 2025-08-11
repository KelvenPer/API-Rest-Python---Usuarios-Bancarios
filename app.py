import requests
import json
import sys

# URL base da nossa API
BASE_URL = "http://127.0.0.1:8000/users"

def print_menu():
    """
    Exibe o menu de opções para o usuário.
    """
    print("\n" + "="*30)
    print("  MENU DE USUÁRIOS BANCÁRIOS  ")
    print("="*30)
    print("1. Criar novo usuário")
    print("2. Listar todos os usuários")
    print("3. Buscar usuário por ID")
    print("4. Atualizar usuário por ID")
    print("5. Deletar usuário por ID")
    print("6. Sair")
    print("="*30)

def create_user_cli():
    """
    Coleta dados do usuário via CLI e cria um novo usuário na API.
    """
    print("\n--- Criar Novo Usuário ---")
    try:
        nome = input("Nome do usuário: ")
        email = input("Email: ")
        numero_da_conta = input("Número da conta: ")

        # Opção para o cartão
        has_card = input("Deseja adicionar informações de cartão? (s/n): ").lower() == 's'
        cartao_data = None
        if has_card:
            numero_cartao = input("Número do cartão: ")
            limite_cartao = float(input("Limite do cartão: "))
            cartao_data = {"numero": numero_cartao, "limite": limite_cartao}
        
        user_data = {
            "nome": nome,
            "email": email,
            "numero_da_conta": numero_da_conta,
            "cartao": cartao_data
        }

        response = requests.post(BASE_URL, json=user_data)
        response.raise_for_status()
        created_user = response.json()
        print("\nUsuário criado com sucesso!")
        print(json.dumps(created_user, indent=4))
    except requests.exceptions.RequestException as e:
        print(f"\nErro ao criar usuário: {e}")
    except ValueError:
        print("\nEntrada inválida para o limite do cartão. Por favor, insira um número.")

def list_all_users_cli():
    """
    Lista todos os usuários cadastrados na API.
    """
    print("\n--- Listar Todos os Usuários ---")
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status()
        users = response.json()
        if users:
            for user in users:
                print(f"ID: {user['id']}, Nome: {user['nome']}, Email: {user['email']}")
        else:
            print("Nenhum usuário cadastrado.")
    except requests.exceptions.RequestException as e:
        print(f"\nErro ao listar usuários: {e}")

def get_user_by_id_cli():
    """
    Busca e exibe os dados de um usuário pelo ID.
    """
    print("\n--- Buscar Usuário por ID ---")
    try:
        user_id = int(input("Digite o ID do usuário: "))
        response = requests.get(f"{BASE_URL}/{user_id}")
        response.raise_for_status()
        user = response.json()
        print("\nUsuário encontrado:")
        print(json.dumps(user, indent=4))
    except requests.exceptions.RequestException as e:
        print(f"\nErro: {e}")
    except ValueError:
        print("\nID inválido. Por favor, insira um número.")

def update_user_cli():
    """
    Atualiza os dados de um usuário existente pelo ID.
    """
    print("\n--- Atualizar Usuário por ID ---")
    try:
        user_id = int(input("Digite o ID do usuário a ser atualizado: "))
        
        print("\nDeixe em branco os campos que você não quer alterar.")
        
        update_data = {}
        nome = input("Novo nome: ")
        if nome:
            update_data["nome"] = nome
        
        email = input("Novo email: ")
        if email:
            update_data["email"] = email
            
        numero_da_conta = input("Novo número da conta: ")
        if numero_da_conta:
            update_data["numero_da_conta"] = numero_da_conta

        # Atualiza o cartão, se necessário
        if input("Deseja atualizar as informações do cartão? (s/n): ").lower() == 's':
            numero_cartao = input("Novo número do cartão: ")
            limite_cartao = input("Novo limite do cartão: ")
            if numero_cartao and limite_cartao:
                update_data["cartao"] = {"numero": numero_cartao, "limite": float(limite_cartao)}
            elif numero_cartao or limite_cartao:
                print("Aviso: Ambos, número e limite, devem ser fornecidos para atualizar o cartão.")
        
        if update_data:
            response = requests.put(f"{BASE_URL}/{user_id}", json=update_data)
            response.raise_for_status()
            updated_user = response.json()
            print("\nUsuário atualizado com sucesso!")
            print(json.dumps(updated_user, indent=4))
        else:
            print("\nNenhuma alteração foi feita.")
            
    except requests.exceptions.RequestException as e:
        print(f"\nErro ao atualizar usuário: {e}")
    except ValueError:
        print("\nID ou limite do cartão inválido. Por favor, insira um número.")

def delete_user_cli():
    """
    Deleta um usuário existente pelo ID.
    """
    print("\n--- Deletar Usuário por ID ---")
    try:
        user_id = int(input("Digite o ID do usuário a ser deletado: "))
        response = requests.delete(f"{BASE_URL}/{user_id}")
        response.raise_for_status()
        print(f"\nUsuário com ID {user_id} deletado com sucesso!")
    except requests.exceptions.RequestException as e:
        print(f"\nErro ao deletar usuário: {e}")
    except ValueError:
        print("\nID inválido. Por favor, insira um número.")

def main():
    """
    Função principal que gerencia o menu CLI.
    """
    while True:
        print_menu()
        choice = input("Escolha uma opção: ")

        if choice == '1':
            create_user_cli()
        elif choice == '2':
            list_all_users_cli()
        elif choice == '3':
            get_user_by_id_cli()
        elif choice == '4':
            update_user_cli()
        elif choice == '5':
            delete_user_cli()
        elif choice == '6':
            print("Saindo...")
            sys.exit()
        else:
            print("Opção inválida. Por favor, escolha uma opção de 1 a 6.")

if __name__ == "__main__":
    main()
