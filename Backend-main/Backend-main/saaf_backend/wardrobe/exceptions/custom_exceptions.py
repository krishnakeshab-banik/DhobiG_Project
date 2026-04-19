from wardrobe.exceptions.base_exception import BaseAppException
from wardrobe.exceptions.error_codes import ErrorCode


class BarcodeAlreadyExistsException(BaseAppException):
    def __init__(self):
        super().__init__(
            message="Cloth with this barcode already exists",
            error_code=ErrorCode.BARCODE_ALREADY_EXISTS,
            status_code=409
        )

class ResourceNotFoundException(BaseAppException):
    def __init__(self, resource="Resource"):
        super().__init__(
            message=f"{resource} not found",
            error_code=ErrorCode.NOT_FOUND,
            status_code=404
        )