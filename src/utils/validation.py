from functools import wraps

from pydantic import BaseModel, ValidationError


def validate_body[M: BaseModel](schema: type[M]):
    """Parse and validate an API Gateway event body against `schema`.

    The wrapped handler is called as `func(body, event, context)`, where `body`
    is the validated model. Invalid or malformed JSON returns a 400.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(event, context):
            try:
                body = schema.model_validate_json(event.get("body") or "")
            except ValidationError as e:
                return {"statusCode": 400, "body": e.json(include_url=False)}
            return func(body, event, context)
        return wrapper
    return decorator
