from src.entities.user import User
from src.repositories.user_repository_interface import UserRepositoryInterface
from src.presenters.user_presenter_interface import UserPresenterInterface


class SavingUseCase:
    def __init__(
        self,
        user_repository: UserRepositoryInterface,
        presenter: UserPresenterInterface
    ):
        self.user_repository = user_repository
        self.presenter = presenter

    def execute(self, user: User) -> None:
        self.user_repository.save(user)
        self.presenter.present(user)
        self._validate_presence(user)
        self._validate_difference(user)

    def _validate_presence(self, user: User) -> None:
        if not user.first_name or not user.last_name:
            raise ValueError("User must have first and last name")

    def _validate_difference(self, user: User) -> None:
        if user.first_name == user.last_name:
            raise ValueError("First name and last name must be different")
