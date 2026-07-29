from fastapi import HTTPException, status

class InvalidTargetException(HTTPException):
    def __init__(self, detail: str = "Invalid target format. Expected IPv4, IPv6, CIDR, or ASN."):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"code": "INVALID_TARGET", "message": detail}
        )

class UnauthorizedScopeException(HTTPException):
    def __init__(self, target: str):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "code": "UNAUTHORIZED_SCOPE",
                "message": f"Target '{target}' is outside the authorized scan scope or is a restricted network."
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
