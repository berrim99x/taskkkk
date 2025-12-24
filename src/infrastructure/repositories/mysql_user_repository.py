from src.repositories.user_repository_interface import UserRepositoryInterface
from src.entities.user import User


class MySQLUserRepository(UserRepositoryInterface):
    def save(self, user: User) -> None:
        print(
            f"[MySQL] Saving user: {user.first_name} {user.last_name}"
        )
