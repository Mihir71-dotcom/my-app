"""Tests for app module."""

import pytest
from app.app import hello


def test_hello():
    """Test the hello function."""
    assert hello() == "Hello, World!"
