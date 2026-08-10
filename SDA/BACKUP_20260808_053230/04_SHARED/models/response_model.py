\"\"\"
RESPONSE MODEL - Standard API Response
\"\"\"

from typing import Optional, Any, Dict, List, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar('T')

class ResponseModel(BaseModel, Generic[T]):
    success: bool = Field(default=True, description="Thanh cong hay khong")
    code: int = Field(default=1000, description="Ma trang thai")
    message: str = Field(default="Success", description="Thong bao")
    data: Optional[T] = Field(default=None, description="Du lieu tra ve")
    errors: Optional[List[Dict[str, Any]]] = Field(default=None, description="Danh sach loi")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="Metadata bo sung")
    
    @classmethod
    def success(cls, data: Any = None, message: str = "Success", metadata: Dict = None):
        return cls(success=True, code=1000, message=message, data=data, metadata=metadata)
    
    @classmethod
    def error(cls, message: str = "Error", code: int = 2000, errors: List[Dict] = None, data: Any = None):
        return cls(success=False, code=code, message=message, data=data, errors=errors)

class PaginationResponse(BaseModel):
    items: List[Any] = Field(description="Danh sach du lieu")
    total: int = Field(description="Tong so ban ghi")
    page: int = Field(description="Trang hien tai")
    limit: int = Field(description="So ban ghi tren trang")
    total_pages: int = Field(description="Tong so trang")
