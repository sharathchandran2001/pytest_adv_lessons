import pytest
import logging

logger = logging.getLogger(__name__)
logger.info("=" * 80)
logger.info("📂 LOADING: test_examples4_hooks.py")
logger.info("=" * 80)


def test_hook_execution_order():
    """
    Test to demonstrate hook execution order.
    Check logs to see:
    1. pytest_runtest_setup
    2. Test execution
    3. pytest_runtest_teardown
    4. pytest_runtest_makereport
    """
    logger.info("🎣 Main test execution")
    assert True


def test_another_hook_demo():
    """Another test to see hook execution"""
    logger.info("🎣 Another test with hooks")
    assert 1 + 1 == 2


@pytest.mark.slow
def test_slow_hook_demo():
    """Test marked as slow - check if hook skips it with --fast flag"""
    logger.info("🎣 Slow test execution")
    assert True


def test_passing_test():
    """Test that passes - check makereport hook logs"""
    logger.info("✅ This test will pass")
    assert True


def test_failing_test():
    """Test that fails - check makereport hook logs"""
    logger.info("❌ This test will fail")
    pytest.fail("Intentional failure to demonstrate hooks")


class TestHooksInClass:
    """Test class to demonstrate hooks work with classes too"""
    
    def test_hook_in_class_one(self):
        logger.info("🎣 Hook test in class - test 1")
        assert True
    
    def test_hook_in_class_two(self):
        logger.info("🎣 Hook test in class - test 2")
        assert True


# Test that demonstrates pytest_collection_modifyitems hook
def test_collection_modification():
    """
    This test demonstrates collection modification.
    The hook logs how many tests were collected.
    Run pytest with -v to see collection info.
    """
    logger.info("📦 Test after collection modification")
    assert True


# Test demonstrating autouse fixture (defined in conftest)
def test_autouse_fixture_demo():
    """
    This test will automatically have log_test_start_end fixture applied.
    Check logs for ▶️ Starting and ✅ Finished messages.
    """
    logger.info("🔄 Test body execution")
    assert True


# Multiple tests to see autouse fixture behavior
def test_autouse_demo_1():
    logger.info("🔄 Autouse demo test 1")
    assert True


def test_autouse_demo_2():
    logger.info("🔄 Autouse demo test 2")
    assert True


def test_autouse_demo_3():
    logger.info("🔄 Autouse demo test 3")
    assert True