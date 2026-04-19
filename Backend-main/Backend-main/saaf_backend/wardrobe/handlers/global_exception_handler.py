from rest_framework.response import Response
from rest_framework import status
from wardrobe.exceptions.base_exception import BaseAppException
from wardrobe.exceptions.error_codes import ErrorCode

def custom_exception_handler(exc, content):
    if isinstance(exc, BaseAppException):
        return Response(
            {
                "success": False,
                "error":{
                    "code": exc.error_code,
                    "message": exc.message
                }
            }, 
            status = exc.status_code 
        )
    
    return Response(
        {
            "success": False,
            "error": {
                "code" : ErrorCode.INTERNAL_SERVER_ERROR,
                "message": "Something went wrong"
            }
        }, 
        status=status.HTTP_500_INTERNAL_SERVER_ERROR 
    )