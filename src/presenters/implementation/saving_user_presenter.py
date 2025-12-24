from src.presenters.user_presenter_interface import UserPresenterInterface
from src.entities.user import User


class SavingUserPresenter(UserPresenterInterface):
    def present(self, user: User) -> None:
        print(f"User saved: {user.first_name} {user.last_name}")
