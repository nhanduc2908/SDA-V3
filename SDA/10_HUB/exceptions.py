# exceptions.py - HUB
class HUBError(Exception): pass
class HUBConnectionError(HUBError): pass
class HUBMessageError(HUBError): pass
class HUBSystemNotFoundError(HUBError): pass
class HUBTimeoutError(HUBError): pass
