from decimal import Decimal

from src.utils.email import render_form_html


def test_renders_each_field():
    form = {"form_id": "contact", "form_fields": {"name": "Ann", "age": 30, "ok": True}}

    assert render_form_html(form) == (
        "<h2>New submission: contact</h2><ul>"
        "<li><strong>name:</strong> Ann</li>"
        "<li><strong>age:</strong> 30</li>"
        "<li><strong>ok:</strong> true</li>"
        "</ul>"
    )


def test_escapes_html_and_template_syntax_and_keeps_line_breaks():
    form = {
        "form_id": "<i>x</i>",
        "form_fields": {"<b>": "<script>{{ params.x }}</script>\nbye"},
    }

    html = render_form_html(form)

    assert "<i>" not in html
    assert "<b>" not in html
    assert "<script>" not in html
    assert "{" not in html
    assert "<br>bye" in html


def test_renders_decimals_as_plain_numbers():
    fields = {"price": Decimal("1.1"), "nested": [Decimal("0.5")]}

    html = render_form_html({"form_id": "order", "form_fields": fields})

    assert "<strong>price:</strong> 1.1<" in html
    assert "<strong>nested:</strong> [0.5]<" in html
