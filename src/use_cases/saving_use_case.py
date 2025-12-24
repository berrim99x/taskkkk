from src.entities.user import User
from src.presenters.user_presenter_interface import UserPresenterInterface
from src.repositories.user_repository_interface import UserRepositoryInterface


class SavingUseCase:
    def __init__(self, user_repository: UserRepositoryInterface,presenter: UserPresenterInterface):
        self.user_repository: UserRepositoryInterface = user_repository
        self.presenter = presenter


    def execute(self, user: User) -> None:
        if not user.first_name or not user.last_name:
            raise ValueError("Invalid user")

        self.user_repository.save(user)
        self.presenter.present(user)
