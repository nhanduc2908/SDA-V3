# exceptions.py - 02_API
class 02_APIError(Exception): pass
class 02_APINotFoundError(02_APIError): pass
class 02_APIValidationError(02_APIError): pass
class 02_APIPermissionError(02_APIError): pass
