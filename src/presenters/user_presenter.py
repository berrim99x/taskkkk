from src.presenters.user_presenter_interface import UserPresenterInterface
from src.view_models.user_view_model import UserViewModel

class UserPresenter(UserPresenterInterface):

    def present_success(self) -> UserViewModel:
        return UserViewModel(
            success=True,
            message="User saved successfully"
        )

    def present_error(self, message: str) -> UserViewModel:
        return UserViewModel(
            success=False,
            message=message
        )
