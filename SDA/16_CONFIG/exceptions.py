# exceptions.py - 16_CONFIG
class 16_CONFIGError(Exception): pass
class 16_CONFIGNotFoundError(16_CONFIGError): pass
class 16_CONFIGValidationError(16_CONFIGError): pass
class 16_CONFIGPermissionError(16_CONFIGError): pass
