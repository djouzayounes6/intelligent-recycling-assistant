"""Tests for sorting guidance."""
from src.suggestions import suggest


def test_electronic_guidance_mentions_ewaste():
    assert "e-waste" in suggest("electronic")
