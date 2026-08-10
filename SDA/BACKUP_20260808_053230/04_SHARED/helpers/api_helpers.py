\"\"\"
API HELPERS - Helpers goi API
\"\"\"

import requests
from typing import Dict, Any, Optional
from ..models.response_model import ResponseModel

class APIHelpers:
    @staticmethod
    def get(url: str, headers: Optional[Dict] = None, params: Optional[Dict] = None) -> ResponseModel:
        try:
            response = requests.get(url, headers=headers, params=params)
            return APIHelpers._handle_response(response)
        except Exception as e:
            return ResponseModel.error(f"Request failed: {str(e)}")
    
    @staticmethod
    def post(url: str, headers: Optional[Dict] = None, data: Optional[Dict] = None) -> ResponseModel:
        try:
            response = requests.post(url, headers=headers, json=data)
            return APIHelpers._handle_response(response)
        except Exception as e:
            return ResponseModel.error(f"Request failed: {str(e)}")
    
    @staticmethod
    def put(url: str, headers: Optional[Dict] = None, data: Optional[Dict] = None) -> ResponseModel:
        try:
            response = requests.put(url, headers=headers, json=data)
            return APIHelpers._handle_response(response)
        except Exception as e:
            return ResponseModel.error(f"Request failed: {str(e)}")
    
    @staticmethod
    def delete(url: str, headers: Optional[Dict] = None) -> ResponseModel:
        try:
            response = requests.delete(url, headers=headers)
            return APIHelpers._handle_response(response)
        except Exception as e:
            return ResponseModel.error(f"Request failed: {str(e)}")
    
    @staticmethod
    def _handle_response(response) -> ResponseModel:
        try:
            data = response.json()
        except:
            data = response.text
        if 200 <= response.status_code < 300:
            return ResponseModel.success(data)
        else:
            return ResponseModel.error(
                message=data.get('message', response.text) if isinstance(data, dict) else str(data),
                code=response.status_code
            )
