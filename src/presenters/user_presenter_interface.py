from abc import ABC, abstractmethod
from src.view_models.user_view_model import UserViewModel

class UserPresenterInterface(ABC):

    @abstractmethod
    def present_success(self) -> UserViewModel:
        pass

    @abstractmethod
    def present_error(self, message: str) -> UserViewModel:
        pass
