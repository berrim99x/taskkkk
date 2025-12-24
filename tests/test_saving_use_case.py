import pytest
from unittest.mock import Mock

from src.use_cases.saving_use_case import SavingUseCase
from src.entities.user import User
from src.repositories.user_repository_interface import UserRepositoryInterface
from src.presenters.user_presenter_interface import UserPresenterInterface



@pytest.mark.parametrize(
    "user",
    [
        User("Islam", "Hala"),
        User("Julian", "Julian"),
        User("Abdelhakim", "Berrim"),
        User("Samir", "Barer"),
        User("Samir", "Samir"),
        User("Ahmed", "Samir"),
    ]
)
def test_saving_user_save_the_user_in_the_repository(user):
    # Arrange
    spy_user_repository = Mock(spec=UserRepositoryInterface)
    spy_user_presenter = Mock(spec=UserPresenterInterface)

    saving_use_case = SavingUseCase(
        user_repository=spy_user_repository,
        presenter=spy_user_presenter
    )

    # Act
    saving_use_case.execute(user)

    # Assert
    spy_user_repository.save.assert_called_once_with(user)



def test_saving_user_calls_presenter():
    # Arrange
    user = User("Islam", "Hala")

    spy_user_repository = Mock(spec=UserRepositoryInterface)
    spy_user_presenter = Mock(spec=UserPresenterInterface)

    saving_use_case = SavingUseCase(
        user_repository=spy_user_repository,
        presenter=spy_user_presenter
    )

    # Act
    saving_use_case.execute(user)

    # Assert
    spy_user_presenter.present.assert_called_once_with(user)
