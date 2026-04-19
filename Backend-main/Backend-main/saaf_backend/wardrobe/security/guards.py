# security/guards.py

class UnauthorizedException(Exception):
    pass

class ForbiddenException(Exception):
    pass

class ValidationException(Exception):
    pass


def validate_authenticated(user_id):
    if not user_id:
        raise UnauthorizedException("User not authenticated")


def validate_owner(request_user_id, resource_user_id):
    if str(request_user_id) != str(resource_user_id):
        raise ForbiddenException("You do not have access to this resource")


def validate_required_fields(data, fields):
    for field in fields:
        if field not in data or data[field] is None:
            raise ValidationException(f"Missing required field: {field}")


def validate_string_length(value, field_name, max_length=255):
    if value and len(value) > max_length:
        raise ValidationException(f"{field_name} too long")