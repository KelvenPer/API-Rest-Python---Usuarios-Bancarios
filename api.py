from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Optional, List

# Crie uma instância do FastAPI
app = FastAPI(
    title="API de Usuários Bancários",
    description="Uma API simples para gerenciar usuários bancários com operações CRUD.",
    version="1.0.0"
)

# Simulamos um banco de dados em memória.
# Em um projeto real, você usaria um banco de dados de verdade.
users_db: Dict[int, 'User'] = {}
user_id_counter = 0

# --- Modelos de dados usando Pydantic ---

# Modelo para o cartão, que é um campo opcional
class Card(BaseModel):
    numero: str = Field(..., description="Número do cartão")
    limite: float = Field(..., gt=0, description="Limite de crédito do cartão")

# Modelo principal para um Usuário
class User(BaseModel):
    id: Optional[int] = Field(None, description="ID do usuário (gerado automaticamente)")
    nome: str = Field(..., description="Nome completo do usuário")
    email: str = Field(..., description="Email do usuário, usado para contato")
    numero_da_conta: str = Field(..., description="Número da conta bancária")
    cartao: Optional[Card] = Field(None, description="Informações do cartão de crédito (opcional)")

# Modelo para atualizar um usuário, onde todos os campos são opcionais
class UserUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[str] = None
    numero_da_conta: Optional[str] = None
    cartao: Optional[Card] = None

# --- Endpoints da API (Operações CRUD) ---

@app.post("/users/", status_code=201, response_model=User, summary="Cria um novo usuário")
async def create_user(user: User):
    """
    Cria um novo usuário bancário com os dados fornecidos.
    
    - **nome**: Nome completo do usuário.
    - **email**: Email do usuário.
    - **numero_da_conta**: Número da conta bancária.
    - **cartao**: Objeto com 'numero' e 'limite' (opcional).
    """
    global user_id_counter
    user_id_counter += 1
    user.id = user_id_counter
    users_db[user.id] = user
    return user

@app.get("/users/", response_model=List[User], summary="Lista todos os usuários")
async def read_users():
    """
    Retorna uma lista de todos os usuários bancários registrados.
    """
    return list(users_db.values())

@app.get("/users/{user_id}", response_model=User, summary="Busca um usuário pelo ID")
async def read_user(user_id: int):
    """
    Busca um usuário específico pelo seu ID.
    
    - **user_id**: O ID único do usuário.
    """
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user

@app.put("/users/{user_id}", response_model=User, summary="Atualiza um usuário existente")
async def update_user(user_id: int, updated_user: UserUpdate):
    """
    Atualiza as informações de um usuário existente.
    
    - **user_id**: O ID único do usuário a ser atualizado.
    - **updated_user**: Um objeto com os campos que você deseja atualizar.
    """
    user_to_update = users_db.get(user_id)
    if not user_to_update:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    
    update_data = updated_user.dict(exclude_unset=True)
    
    # Atualiza o modelo existente com os novos dados
    for key, value in update_data.items():
        setattr(user_to_update, key, value)
    
    users_db[user_id] = user_to_update
    return user_to_update

@app.delete("/users/{user_id}", status_code=204, summary="Deleta um usuário")
async def delete_user(user_id: int):
    """
    Deleta um usuário permanentemente.
    
    - **user_id**: O ID único do usuário a ser deletado.
    """
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    del users_db[user_id]
    return {"message": "Usuário deletado com sucesso"}

