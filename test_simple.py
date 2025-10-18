import pytest
import logging

logger = logging.getLogger(__name__)

def test_basic():
    """Simple test to verify setup"""
    logger.info("✅ Basic test running")
    assert True

def test_addition():
    """Test basic math"""
    logger.info("🧮 Testing addition")
    assert 1 + 1 == 2

@pytest.mark.smoke
def test_with_marker():
    """Test with smoke marker"""
    logger.info("💨 Smoke test running")
    assert "hello".upper() == "HELLO"