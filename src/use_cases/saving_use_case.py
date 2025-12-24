from src.entities.user import User
from src.repositories.user_repository_interface import UserRepositoryInterface
from src.presenters.user_presenter_interface import UserPresenterInterface


class SavingUseCase:
    def __init__(self, user_repository, presenter):
        self.user_repository = user_repository
        self.presenter = presenter

    def execute(self, user: User):

        # 🔴 Business Rules
        if not user.first_name or not user.last_name:
            raise ValueError("First name and last name are required")

        if user.first_name == user.last_name:
            raise ValueError("First name and last name cannot be the same")

        # 🟢 Normal flow
        self.user_repository.save(user)
        return self.presenter.present_success()
