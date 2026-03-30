class AlreadyDefinedException(Exception):
    """Raised when a conflict occurs while registering biomarkers."""

    def __init__(self, message: str = "Content ID already introduced in database") -> None:
        super().__init__(message)
