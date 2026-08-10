\"\"\"
SCHEMA VALIDATORS - Validators cho schema
\"\"\"

from typing import Dict, Any, List
from pydantic import BaseModel, ValidationError
from ..exceptions.base_exceptions import ValidationError as AppValidationError

class SchemaValidator:
    @staticmethod
    def validate(schema: BaseModel, data: Dict[str, Any]) -> BaseModel:
        try:
            return schema(**data)
        except ValidationError as e:
            errors = []
            for error in e.errors():
                errors.append({
                    "field": ".".join(str(loc) for loc in error["loc"]),
                    "message": error["msg"],
                    "type": error["type"]
                })
            raise AppValidationError("Validation failed", errors)
    
    @staticmethod
    def validate_partial(schema: BaseModel, data: Dict[str, Any]) -> BaseModel:
        try:
            schema_fields = set(schema.model_fields.keys())
            filtered_data = {k: v for k, v in data.items() if k in schema_fields}
            return schema(**filtered_data)
        except ValidationError as e:
            errors = []
            for error in e.errors():
                errors.append({
                    "field": ".".join(str(loc) for loc in error["loc"]),
                    "message": error["msg"],
                    "type": error["type"]
                })
            raise AppValidationError("Validation failed", errors)
    
    @staticmethod
    def validate_list(schema: BaseModel, data_list: List[Dict[str, Any]]) -> List[BaseModel]:
        results = []
        errors = []
        for idx, data in enumerate(data_list):
            try:
                results.append(schema(**data))
            except ValidationError as e:
                for error in e.errors():
                    errors.append({
                        "index": idx,
                        "field": ".".join(str(loc) for loc in error["loc"]),
                        "message": error["msg"]
                    })
        if errors:
            raise AppValidationError("Validation failed", errors)
        return results
