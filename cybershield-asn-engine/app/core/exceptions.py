from fastapi import HTTPException, status

class CyberShieldException(Exception):
    def __init__(self, message: str, code: str = "INTERNAL_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)

class InvalidIPException(HTTPException):
    def __init__(self, detail: str = "Invalid IP address provided."):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"code": "INVALID_IP", "message": detail}
        )

class PrivateIPException(HTTPException):
    def __init__(self, ip: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "code": "REJECTED_PRIVATE_IP",
                "message": f"IP '{ip}' is a private/loopback/reserved IP address and cannot be analyzed."
            }
        )

class ResourceNotFoundException(HTTPException):
    def __init__(self, resource_name: str, identifier: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "code": "NOT_FOUND",
                "message": f"{resource_name} with identifier '{identifier}' was not found."
            }
        )
