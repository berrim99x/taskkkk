from fastapi import APIRouter
from src.DTO.user_dto import UserDTO
from src.use_cases.saving_use_case import SavingUseCase
router = APIRouter()

# هذا المتغير سيتم حقنه من main.py
saving_use_case = None


@router.post("/users")
def create_user(user_dto: UserDTO):
    result = saving_use_case.execute(user_dto)
    return result
