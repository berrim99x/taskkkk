from src.entities.user import User
from src.repositories.user_repository_interface import UserRepositoryInterface
from src.presenters.user_presenter_interface import UserPresenterInterface
from src.DTO.user_dto import UserDTO


class SavingUseCase:
    def __init__(
        self,
        user_repository: UserRepositoryInterface,
        presenter: UserPresenterInterface
    ):
        self.user_repository = user_repository
        self.presenter = presenter

    def execute(self, user_dto: UserDTO):
        # --- Transform DTO to Entity ---
        user = User(
            first_name=user_dto.first_name,
            last_name=user_dto.last_name
        )

        # --- Business Rules ---
        if not user.first_name or not user.last_name:
            raise ValueError("First name and last name must not be empty")

        if user.first_name == user.last_name:
            raise ValueError("First name must be different from last name")

        # --- Persistence ---
        self.user_repository.save(user)

        # --- Presentation ---
        return self.presenter.present_success()
