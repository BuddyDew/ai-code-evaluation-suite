"""Typed domain and API models."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class Example(BaseModel):
    input: str
    output: str
    explanation: str | None = None


class TestCase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9-]+$")
    name: str
    visibility: Literal["visible", "hidden"]
    mode: Literal["direct", "retry", "pagination"] = "direct"
    input: dict[str, Any]
    expected: Any = None
    expected_exception: str | None = None


class TaskDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=r"^[a-z0-9-]+$")
    title: str
    summary: str
    difficulty: Literal["introductory", "intermediate", "advanced"]
    category: str
    instructions: str
    function_name: str
    signature: str
    starter_code: str
    time_limit_seconds: float = Field(gt=0, le=10)
    memory_limit_mb: int = Field(ge=64, le=512)
    examples: list[Example] = Field(min_length=1)
    tests: list[TestCase] = Field(min_length=2)

    @property
    def visible_tests(self) -> list[TestCase]:
        return [test for test in self.tests if test.visibility == "visible"]

    @property
    def hidden_tests(self) -> list[TestCase]:
        return [test for test in self.tests if test.visibility == "hidden"]

