from src.use_cases.saving_use_case import SavingUseCase
from src.entities.user import User


class SavingUserController:
    def __init__(self, saving_use_case: SavingUseCase):
        self.saving_use_case = saving_use_case

    def handle(self, first_name: str, last_name: str) -> None:
        user = User(first_name=first_name, last_name=last_name)
        self.saving_use_case.execute(user)
