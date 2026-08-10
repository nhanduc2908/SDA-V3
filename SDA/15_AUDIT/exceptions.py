# exceptions.py - 15_AUDIT
class 15_AUDITError(Exception): pass
class 15_AUDITNotFoundError(15_AUDITError): pass
class 15_AUDITValidationError(15_AUDITError): pass
class 15_AUDITPermissionError(15_AUDITError): pass
