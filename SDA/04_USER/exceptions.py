# exceptions.py - 04_USER
class 04_USERError(Exception): pass
class 04_USERNotFoundError(04_USERError): pass
class 04_USERValidationError(04_USERError): pass
class 04_USERPermissionError(04_USERError): pass
