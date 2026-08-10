# exceptions.py - 03_AUTH
class 03_AUTHError(Exception): pass
class 03_AUTHNotFoundError(03_AUTHError): pass
class 03_AUTHValidationError(03_AUTHError): pass
class 03_AUTHPermissionError(03_AUTHError): pass
