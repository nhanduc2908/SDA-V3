# exceptions.py - 19_SESSION
class 19_SESSIONError(Exception): pass
class 19_SESSIONNotFoundError(19_SESSIONError): pass
class 19_SESSIONValidationError(19_SESSIONError): pass
class 19_SESSIONPermissionError(19_SESSIONError): pass
