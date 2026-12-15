import json
from html import escape
from typing import Any


def render_form_html(form: dict[str, Any]) -> str:
    """Render a submitted form as an HTML email body."""
    items = "".join(
        f"<li><strong>{_to_html(name)}:</strong> {_to_html(value)}</li>"
        for name, value in form["form_fields"].items()
    )
    return f"<h2>New submission: {_to_html(form['form_id'])}</h2><ul>{items}</ul>"


def _to_html(value: Any) -> str:
    if isinstance(value, str):
        text = value
    else:
        # The form schema parses decimal numbers as Decimal, which json cannot encode.
        text = json.dumps(value, ensure_ascii=False, default=float)
    # Braces are escaped so Brevo does not treat submitted text as template syntax.
    return (
        escape(text).replace("{", "&#123;").replace("}", "&#125;").replace("\n", "<br>")
    )
