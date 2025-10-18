import pytest
import logging

logger = logging.getLogger(__name__)
logger.info("=" * 80)
logger.info("📂 LOADING: test_examples3_parametrize.py")
logger.info("=" * 80)


# Simple parametrization
@pytest.mark.parametrize("input_value,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
    (4, 8)
])
def test_multiply_by_two(input_value, expected):
    """Simple parametrized test"""
    logger.info(f"🔢 Testing: {input_value} * 2 = {expected}")
    assert input_value * 2 == expected


# Multiple parameters
@pytest.mark.parametrize("a,b,result", [
    (1, 1, 2),
    (2, 3, 5),
    (10, 20, 30),
    (100, 200, 300)
])
def test_addition(a, b, result):
    """Test with multiple parameters"""
    logger.info(f"➕ Testing: {a} + {b} = {result}")
    assert a + b == result


# String parametrization
@pytest.mark.parametrize("name", [
    "Alice",
    "Bob",
    "Charlie",
    "Diana"
])
def test_greet_user(name):
    """Test with string parameters"""
    logger.info(f"👋 Greeting: {name}")
    greeting = f"Hello, {name}!"
    assert name in greeting


# Dictionary parametrization
@pytest.mark.parametrize("user_data", [
    {"name": "Alice", "age": 25, "role": "admin"},
    {"name": "Bob", "age": 30, "role": "user"},
    {"name": "Charlie", "age": 35, "role": "guest"}
])
def test_user_validation(user_data):
    """Test with dictionary parameters"""
    logger.info(f"👤 Validating user: {user_data['name']} ({user_data['role']})")
    assert "name" in user_data
    assert "age" in user_data
    assert user_data["age"] > 0


# Nested parametrization - Cartesian product
@pytest.mark.parametrize("browser", ["chrome", "firefox", "safari"])
@pytest.mark.parametrize("viewport", ["mobile", "tablet", "desktop"])
def test_cross_browser_viewport(browser, viewport):
    """Test creating all combinations of browser and viewport"""
    logger.info(f"🌐📱 Testing {browser} on {viewport}")
    assert browser in ["chrome", "firefox", "safari"]
    assert viewport in ["mobile", "tablet", "desktop"]


# Using pytest.param for custom test IDs
@pytest.mark.parametrize("test_input,expected", [
    pytest.param("3+5", 8, id="addition"),
    pytest.param("2*4", 8, id="multiplication"),
    pytest.param("10-2", 8, id="subtraction"),
    pytest.param("16/2", 8, id="division")
])
def test_eval_with_custom_ids(test_input, expected):
    """Test with custom IDs for better readability"""
    logger.info(f"🧮 Evaluating: {test_input} = {expected}")
    assert eval(test_input) == expected


# Parametrized fixture
def test_browser_parametrized(browser):
    """Test using parametrized fixture from conftest"""
    logger.info(f"🌐 Testing with browser: {browser}")
    assert browser in ["chrome", "firefox", "safari"]


def test_user_credentials_parametrized(user_credentials):
    """Test using parametrized fixture with dicts"""
    logger.info(f"🔐 Testing with user: {user_credentials['user']}")
    assert user_credentials["role"] in ["admin", "guest"]


# Indirect parametrization (with fixture)
@pytest.fixture
def setup_database(request):
    """Fixture that receives parameters"""
    db_type = request.param
    logger.info(f"💾 Setting up {db_type} database")
    return f"{db_type}_connection"


@pytest.mark.parametrize("setup_database", ["mysql", "postgres", "mongodb"], indirect=True)
def test_database_operations(setup_database):
    """Test with indirect parametrization"""
    logger.info(f"💾 Operating on: {setup_database}")
    assert "connection" in setup_database


# Parametrize with marks
@pytest.mark.parametrize("number,is_even", [
    pytest.param(2, True, marks=pytest.mark.smoke),
    pytest.param(3, False),
    pytest.param(4, True, marks=pytest.mark.smoke),
    pytest.param(5, False),
    pytest.param(100, True, marks=[pytest.mark.smoke, pytest.mark.critical])
])
def test_even_numbers(number, is_even):
    """Test with conditional markers on parameters"""
    logger.info(f"🔢 Testing if {number} is even: {is_even}")
    assert (number % 2 == 0) == is_even


# Parametrize class
@pytest.mark.parametrize("value", [1, 2, 3])
class TestParametrizedClass:
    """All tests in this class run with each parameter"""
    
    def test_greater_than_zero(self, value):
        logger.info(f"✓ Class test 1: {value} > 0")
        assert value > 0
    
    def test_less_than_ten(self, value):
        logger.info(f"✓ Class test 2: {value} < 10")
        assert value < 10


# Multiple parametrize decorators combined
@pytest.mark.parametrize("x", [1, 2])
@pytest.mark.parametrize("y", [3, 4])
@pytest.mark.parametrize("operation", ["add", "multiply"])
def test_multiple_parametrize(x, y, operation):
    """Test with multiple parametrize creating all combinations"""
    if operation == "add":
        result = x + y
        logger.info(f"➕ {x} + {y} = {result}")
    else:
        result = x * y
        logger.info(f"✖️ {x} * {y} = {result}")
    assert result > 0