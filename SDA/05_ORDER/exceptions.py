# exceptions.py - 05_ORDER
class 05_ORDERError(Exception): pass
class 05_ORDERNotFoundError(05_ORDERError): pass
class 05_ORDERValidationError(05_ORDERError): pass
class 05_ORDERPermissionError(05_ORDERError): pass
