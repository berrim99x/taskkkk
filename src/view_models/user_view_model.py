from dataclasses import dataclass

@dataclass
class UserViewModel:
    success: bool
    message: str
