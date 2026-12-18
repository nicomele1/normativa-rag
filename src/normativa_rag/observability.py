"""Optional OpenTelemetry tracing with a no-op local fallback."""

from contextlib import contextmanager
from typing import Iterator


@contextmanager
def span(name: str) -> Iterator[None]:
    """Create a console/OTLP span when OpenTelemetry is installed."""
    try:
        from opentelemetry import trace
    except ImportError:
        yield
        return
    tracer = trace.get_tracer("normativa_rag")
    with tracer.start_as_current_span(name):
        yield
