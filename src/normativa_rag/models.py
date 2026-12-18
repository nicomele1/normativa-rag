"""Shared domain models."""

from typing import Literal

from pydantic import BaseModel, Field


class Chunk(BaseModel):
    chunk_id: str
    document_id: str
    title: str
    text: str
    section: str = ""
    page: int = 1
    document_type: str = "official"
    date: str | None = None
    access_level: Literal["public", "internal"] = "public"


class SearchFilters(BaseModel):
    document_type: str | None = None
    date_from: str | None = None
    date_to: str | None = None


class Citation(BaseModel):
    chunk_id: str
    document: str
    section: str
    page: int


class Answer(BaseModel):
    answer: str
    citations: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)
    abstained: bool = False
    needs_human_review: bool = False


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)
    mode: Literal["rag", "agent"] = "rag"
    role: Literal["public", "internal"] = "public"
    filters: SearchFilters = Field(default_factory=SearchFilters)


class AskResponse(BaseModel):
    answer: Answer
    citations: list[Citation]
    tool_calls: list[str] = Field(default_factory=list)
    latency_ms: float
    input_tokens: int = 0
    output_tokens: int = 0
    estimated_cost_usd: float = 0.0
    prompt_version: str
    model_version: str
    index_version: str
