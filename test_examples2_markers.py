import pytest
import logging
import time

logger = logging.getLogger(__name__)
logger.info("=" * 80)
logger.info("📂 LOADING: test_examples2_markers.py")
logger.info("=" * 80)


@pytest.mark.smoke
def test_smoke_basic():
    """Basic smoke test"""
    logger.info("💨 Running smoke test - basic")
    assert True


@pytest.mark.smoke
@pytest.mark.critical
def test_smoke_critical():
    """Critical smoke test with multiple markers"""
    logger.info("💨🔴 Running critical smoke test")
    assert 1 + 1 == 2


@pytest.mark.slow
def test_slow_operation():
    """Test marked as slow"""
    logger.info("🐌 Running slow test (will be skipped with --fast flag)")
    time.sleep(0.1)  # Simulate slow operation
    assert True


@pytest.mark.integration
def test_integration_database():
    """Integration test for database"""
    logger.info("🔗 Running integration test - database")
    assert True


@pytest.mark.integration
@pytest.mark.api
def test_integration_api():
    """Integration test for API"""
    logger.info("🔗🌐 Running integration test - API")
    assert True


@pytest.mark.unit
def test_unit_calculation():
    """Unit test for calculation"""
    logger.info("🧪 Running unit test - calculation")
    result = 5 * 5
    assert result == 25


@pytest.mark.unit
@pytest.mark.smoke
def test_unit_string_operation():
    """Unit test for string operation"""
    logger.info("🧪💨 Running unit test - string")
    result = "hello".upper()
    assert result == "HELLO"


@pytest.mark.database
def test_database_connection():
    """Test requiring database"""
    logger.info("💾 Running database test")
    assert True


@pytest.mark.api
def test_api_endpoint():
    """API endpoint test"""
    logger.info("🌐 Running API test")
    assert True


@pytest.mark.critical
def test_critical_path():
    """Critical path test"""
    logger.info("🔴 Running critical path test")
    assert True


# Parametrize with markers
@pytest.mark.parametrize("value,expected", [
    pytest.param(1, 2, marks=pytest.mark.smoke),
    pytest.param(5, 10, marks=pytest.mark.slow),
    pytest.param(10, 20, marks=[pytest.mark.critical, pytest.mark.smoke])
])
def test_parametrized_with_markers(value, expected):
    """Test with parametrized markers"""
    logger.info(f"🎯 Parametrized test: {value} * 2 = {expected}")
    assert value * 2 == expected


# Skip and xfail markers
@pytest.mark.skip(reason="Feature not implemented yet")
def test_skipped():
    """Test that is skipped"""
    logger.info("⏭️  This should not run")
    assert False


@pytest.mark.skipif(pytest.__version__ < "7.0", reason="Requires pytest 7.0+")
def test_conditional_skip():
    """Test skipped conditionally"""
    logger.info("⏭️  Conditional skip test")
    assert True


@pytest.mark.xfail(reason="Known bug #123")
def test_expected_failure():
    """Test expected to fail"""
    logger.info("❌ Expected to fail")
    assert False


@pytest.mark.xfail(strict=True)
def test_strict_xfail():
    """Test that must fail"""
    logger.info("❌ Strict xfail - must fail")
    assert False


# Custom marker combinations
class TestMarkerCombinations:
    """Test class with marker combinations"""
    
    @pytest.mark.smoke
    @pytest.mark.unit
    def test_combo_smoke_unit(self):
        logger.info("🔄 Test with smoke + unit markers")
        assert True
    
    @pytest.mark.integration
    @pytest.mark.database
    @pytest.mark.critical
    def test_combo_integration_db_critical(self):
        logger.info("🔄 Test with integration + database + critical markers")
        assert True
    
    @pytest.mark.slow
    @pytest.mark.integration
    def test_combo_slow_integration(self):
        logger.info("🔄 Test with slow + integration markers")
        time.sleep(0.05)
        assert True