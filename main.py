from fastapi import FastAPI

from src.use_cases.saving_use_case import SavingUseCase
from src.infrastructure.repositories.mysql_user_repository import MySQLUserRepository
from src.presenters.user_presenter import UserPresenter
from src.controllers.user_controller import router as user_router

# -------------------------
# Dependency Injection
# -------------------------

user_repository = MySQLUserRepository()
presenter = UserPresenter()

saving_use_case = SavingUseCase(
    user_repository=user_repository,
    presenter=presenter
)

# -------------------------
# FastAPI App
# -------------------------

app = FastAPI(
    title="User Management API",
    description="Clean Architecture Example",
    version="1.0.0"
)

# Inject UseCase into controller (manual DI)
import src.controllers.user_controller as user_controller
user_controller.saving_use_case = saving_use_case

# Register routes
app.include_router(user_router)
