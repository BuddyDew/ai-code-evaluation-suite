from __future__ import annotations

from ai_code_evaluator.export_openapi import default_schema_path, render_openapi_document


def test_committed_openapi_document_matches_fastapi_contract() -> None:
    schema_path = default_schema_path()

    assert schema_path.is_file()
    assert schema_path.read_text(encoding="utf-8") == render_openapi_document()
