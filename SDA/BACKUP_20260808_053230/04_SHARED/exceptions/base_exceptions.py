\"\"\"
BASE EXCEPTIONS - Custom Exceptions
\"\"\"

class SDAException(Exception):
    def __init__(self, message: str = "An error occurred", code: int = 2000):
        self.message = message
        self.code = code
        super().__init__(message)

class ValidationError(SDAException):
    def __init__(self, message: str = "Validation error", errors: list = None):
        super().__init__(message, code=2001)
        self.errors = errors or []

class AuthenticationError(SDAException):
    def __init__(self, message: str = "Authentication required"):
        super().__init__(message, code=2004)

class PermissionError(SDAException):
    def __init__(self, message: str = "Permission denied"):
        super().__init__(message, code=2005)

class NotFoundError(SDAException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, code=2002)

class DuplicateError(SDAException):
    def __init__(self, message: str = "Duplicate entry"):
        super().__init__(message, code=2003)
