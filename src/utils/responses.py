def response(status_code: int, body: str) -> dict:
    """Build an API Gateway response that browsers on other origins can read."""
    return {
        "statusCode": status_code,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": body,
    }
