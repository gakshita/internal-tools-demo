STAFF: dict[str, str] = {"ops": "hunter2", "finance": "correct-horse"}


def check_password(user: str, password: str) -> bool:
    """Whether the password is the staff member's."""
    return STAFF.get(user) == password
