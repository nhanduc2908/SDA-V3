# exceptions.py - 29_NOC
class 29_NOCError(Exception): pass
class 29_NOCNotFoundError(29_NOCError): pass
class 29_NOCValidationError(29_NOCError): pass
class 29_NOCPermissionError(29_NOCError): pass
