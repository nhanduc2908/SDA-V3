# exceptions.py - 01_APP
class 01_APPError(Exception): pass
class 01_APPNotFoundError(01_APPError): pass
class 01_APPValidationError(01_APPError): pass
class 01_APPPermissionError(01_APPError): pass
