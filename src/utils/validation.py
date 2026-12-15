from collections.abc import Callable
from functools import wraps
from typing import Any

from pydantic import BaseModel, ValidationError

from src.utils.responses import response

type Event = dict[str, Any]
type Response = dict[str, Any]
type Handler = Callable[[Event, Any], Response]


def validate_body[M: BaseModel](
    schema: type[M],
) -> Callable[[Callable[[M, Event, Any], Response]], Handler]:
    """Parse and validate an API Gateway event body against `schema`.

    The wrapped handler is called as `func(body, event, context)`, where `body`
    is the validated model. Invalid or malformed JSON returns a 400.
    """

    def decorator(func: Callable[[M, Event, Any], Response]) -> Handler:
        @wraps(func)
        def wrapper(event: Event, context: Any) -> Response:
            try:
                body = schema.model_validate_json(event.get("body") or "")
            except ValidationError as e:
                return response(400, e.json(include_url=False))
            return func(body, event, context)

        return wrapper

    return decorator
