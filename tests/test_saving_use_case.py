import pytest
from unittest.mock import Mock

from src.use_cases.saving_use_case import SavingUseCase
from src.entities.user import User
from src.repositories.user_repository_interface import UserRepositoryInterface
from src.presenters.user_presenter_interface import UserPresenterInterface


# --------------------------------------------------
# Shared test data
# --------------------------------------------------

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

def test_execute_saves_user_in_repository(user):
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

@pytest.mark.parametrize(
    "user",
    [
        User("Islam", "Hala"),
        User("Julian", "Julian"),
        User("Abdelhakim", "Berrim"),
        User("Samir", "Barer"),
        User("Samir", "Fahad"),
        User("Ahmed", "Samir"),
    ]
)

def test_execute_calls_presenter(user):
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
    spy_user_presenter.present.assert_called_once_with(user)

def test_execute_raises_error_when_user_is_invalid():
    # Arrange
    invalid_user = User("", "")
    repo = Mock(spec=UserRepositoryInterface)
    presenter = Mock(spec=UserPresenterInterface)

    use_case = SavingUseCase(
        user_repository=repo,
        presenter=presenter
    )

    # Act / Assert
    with pytest.raises(ValueError):
        use_case.execute(invalid_user)

def test_execute_raises_error_when_first_name_equals_last_name():
    # Arrange
    invalid_user = User("Samir", "Samir")
    repo = Mock(spec=UserRepositoryInterface)
    presenter = Mock(spec=UserPresenterInterface)

    use_case = SavingUseCase(
        user_repository=repo,
        presenter=presenter
    )

    # Act / Assert
    with pytest.raises(ValueError):
        use_case.execute(invalid_user)