# exceptions.py - 06_PAYMENT
class 06_PAYMENTError(Exception): pass
class 06_PAYMENTNotFoundError(06_PAYMENTError): pass
class 06_PAYMENTValidationError(06_PAYMENTError): pass
class 06_PAYMENTPermissionError(06_PAYMENTError): pass
