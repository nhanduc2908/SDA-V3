# exceptions.py - 07_INVENTORY
class 07_INVENTORYError(Exception): pass
class 07_INVENTORYNotFoundError(07_INVENTORYError): pass
class 07_INVENTORYValidationError(07_INVENTORYError): pass
class 07_INVENTORYPermissionError(07_INVENTORYError): pass
