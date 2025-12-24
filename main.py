from src.controllers.saving_user_controller import SavingUserController
from src.use_cases.saving_use_case import SavingUseCase
from src.infrastructure.repositories.mysql_user_repository import MySQLUserRepository
from src.presenters.implementation.saving_user_presenter import SavingUserPresenter


def main():
    # Infrastructure
    user_repository = MySQLUserRepository()
    presenter = SavingUserPresenter()

    # Use Case
    saving_use_case = SavingUseCase(
        user_repository=user_repository,
        presenter=presenter
    )

    # Controller (Entry Point)
    controller = SavingUserController(saving_use_case)

    # Simulate external request
    controller.handle(
        first_name="Abdelhakim",
        last_name="Berrim"
    )


if __name__ == "__main__":
    main()
