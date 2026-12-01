"""Data model for one analyzed report and its performance numbers."""

from dataclasses import dataclass


@dataclass
class Analysis:
    result: dict
    elapsed_seconds: float

    @property
    def input_tokens(self) -> int:
        return self.result.get("usage", {}).get("input_tokens", 0)

    @property
    def tokens_per_second(self) -> float:
        return self.input_tokens / self.elapsed_seconds
