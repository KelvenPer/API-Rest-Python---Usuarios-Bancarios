import requests
import json

# URL base da nossa API, que deve estar rodando em http://127.0.0.1:8000
BASE_URL = "http://127.0.0.1:8000/users"

def create_user(user_data):
    """
    Cria um novo usuário na API.

    Args:
        user_data (dict): Dicionário com os dados do novo usuário.

    Returns:
        dict: O objeto do usuário criado ou None em caso de erro.
    """
    try:
        print(f"Enviando dados para criação de usuário: {user_data}")
        response = requests.post(BASE_URL, json=user_data)
        response.raise_for_status()
        print(f"Usuário criado com sucesso! Status Code: {response.status_code}")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao criar usuário: {e}")
        return None

def read_all_users():
    """
    Busca e retorna a lista de todos os usuários da API.

    Returns:
        list: Uma lista de dicionários de usuários ou None em caso de erro.
    """
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status()
        print(f"Lista de usuários obtida com sucesso! Status Code: {response.status_code}")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar todos os usuários: {e}")
        return None

def read_user_by_id(user_id):
    """
    Busca um usuário específico pelo ID.

    Args:
        user_id (int): O ID do usuário a ser buscado.

    Returns:
        dict: O objeto do usuário ou None se não for encontrado.
    """
    try:
        response = requests.get(f"{BASE_URL}/{user_id}")
        response.raise_for_status()
        print(f"Usuário com ID {user_id} encontrado! Status Code: {response.status_code}")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar usuário {user_id}: {e}")
        return None

def update_user(user_id, updated_data):
    """
    Atualiza um usuário existente pelo ID.

    Args:
        user_id (int): O ID do usuário a ser atualizado.
        updated_data (dict): Dicionário com os dados a serem atualizados.

    Returns:
        dict: O objeto do usuário atualizado ou None em caso de erro.
    """
    try:
        print(f"Enviando dados para atualização do usuário {user_id}: {updated_data}")
        response = requests.put(f"{BASE_URL}/{user_id}", json=updated_data)
        response.raise_for_status()
        print(f"Usuário {user_id} atualizado com sucesso! Status Code: {response.status_code}")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Erro ao atualizar usuário {user_id}: {e}")
        return None

def delete_user(user_id):
    """
    Deleta um usuário pelo ID.

    Args:
        user_id (int): O ID do usuário a ser deletado.

    Returns:
        bool: True se a exclusão for bem-sucedida, False caso contrário.
    """
    try:
        response = requests.delete(f"{BASE_URL}/{user_id}")
        response.raise_for_status()
        print(f"Usuário com ID {user_id} deletado com sucesso! Status Code: {response.status_code}")
        return True
    except requests.exceptions.RequestException as e:
        print(f"Erro ao deletar usuário {user_id}: {e}")
        return False

# Bloco principal para testar as funções
if __name__ == "__main__":
    
    # 1. Dados para o novo usuário
    new_user_data = {
        "nome": "João da Silva",
        "email": "joao.silva@email.com",
        "numero_da_conta": "12345-6",
        "cartao": {
            "numero": "1111222233334444",
            "limite": 2000.00
        }
    }
    
    # --- Teste de criação e leitura ---
    print("--- 1. CRIANDO NOVO USUÁRIO ---")
    created_user = create_user(new_user_data)
    if created_user:
        new_user_id = created_user.get("id")
        print(f"Novo usuário criado com ID: {new_user_id}")
        print("-" * 30)

        # --- Teste de leitura individual ---
        print("\n--- 2. LENDO O USUÁRIO RECÉM-CRIADO ---")
        user_read = read_user_by_id(new_user_id)
        if user_read:
            print("Dados do usuário lido:")
            print(json.dumps(user_read, indent=4))
        print("-" * 30)

        # --- Teste de atualização ---
        print("\n--- 3. ATUALIZANDO O EMAIL DO USUÁRIO ---")
        update_data = {"email": "joao.silva_novo@email.com"}
        updated_user = update_user(new_user_id, update_data)
        if updated_user:
            print("Dados do usuário após a atualização:")
            print(json.dumps(updated_user, indent=4))
        print("-" * 30)

        # --- Teste de leitura de todos os usuários ---
        print("\n--- 4. LENDO TODOS OS USUÁRIOS (Antes de deletar) ---")
        all_users_before_delete = read_all_users()
        if all_users_before_delete:
            print(f"Total de usuários na API: {len(all_users_before_delete)}")
        print("-" * 30)

        # --- Teste de deleção ---
        print("\n--- 5. DELETANDO O USUÁRIO ---")
        if delete_user(new_user_id):
            print(f"Verificando se o usuário {new_user_id} foi realmente deletado...")
        print("-" * 30)

        # --- Teste final de leitura de todos os usuários ---
        print("\n--- 6. LENDO TODOS OS USUÁRIOS (Após deletar) ---")
        all_users_after_delete = read_all_users()
        if all_users_after_delete:
            print(f"Total de usuários na API: {len(all_users_after_delete)}")
            if len(all_users_before_delete) == len(all_users_after_delete) + 1:
                print("Exclusão bem-sucedida! O número de usuários diminuiu.")
            else:
                print("A exclusão pode não ter funcionado como esperado.")

