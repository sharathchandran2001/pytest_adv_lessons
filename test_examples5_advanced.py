import pytest
import logging

logger = logging.getLogger(__name__)
logger.info("=" * 80)
logger.info("📂 LOADING: test_examples5_advanced.py")
logger.info("=" * 80)


# ============================================================================
# FIXTURE FINALIZATION - Proper cleanup
# ============================================================================

@pytest.fixture
def resource_with_cleanup():
    """Demonstrates proper resource cleanup"""
    logger.info("🔧 Setting up resource")
    resource = {"connection": "active", "data": [1, 2, 3]}
    
    yield resource
    
    # Cleanup code runs even if test fails
    logger.info("🧹 Cleaning up resource")
    resource["connection"] = "closed"


def test_resource_cleanup(resource_with_cleanup):
    """Test using resource with guaranteed cleanup"""
    logger.info(f"📊 Using resource: {resource_with_cleanup}")
    assert resource_with_cleanup["connection"] == "active"


# ============================================================================
# FIXTURE FACTORIES - Creating multiple instances
# ============================================================================

@pytest.fixture
def make_user():
    """Factory fixture that returns a function"""
    logger.info("🏭 Creating user factory")
    
    def _make_user(name, role="user"):
        logger.info(f"👤 Creating user: {name} ({role})")
        return {"name": name, "role": role, "active": True}
    
    return _make_user


def test_fixture_factory(make_user):
    """Test using fixture factory to create multiple users"""
    user1 = make_user("Alice", "admin")
    user2 = make_user("Bob")
    user3 = make_user("Charlie", "guest")
    
    logger.info(f"✅ Created {len([user1, user2, user3])} users")
    assert user1["role"] == "admin"
    assert user2["role"] == "user"
    assert user3["role"] == "guest"


# ============================================================================
# USING request OBJECT
# ============================================================================

@pytest.fixture
def dynamic_fixture(request):
    """Fixture that uses request object for dynamic behavior"""
    test_name = request.node.name
    test_module = request.module.__name__
    
    logger.info(f"🎯 Dynamic fixture for test: {test_name}")
    logger.info(f"📦 In module: {test_module}")
    
    # Access markers
    markers = [marker.name for marker in request.node.iter_markers()]
    logger.info(f"🏷️  Test markers: {markers}")
    
    return {
        "test_name": test_name,
        "module": test_module,
        "markers": markers
    }


@pytest.mark.smoke
@pytest.mark.critical
def test_request_object(dynamic_fixture):
    """Test demonstrating request object usage"""
    logger.info(f"📋 Fixture info: {dynamic_fixture}")
    assert dynamic_fixture["test_name"] == "test_request_object"
    assert "smoke" in dynamic_fixture["markers"]
    assert "critical" in dynamic_fixture["markers"]


# ============================================================================
# CONDITIONAL FIXTURES
# ============================================================================

@pytest.fixture
def conditional_setup(request, env):
    """Fixture that behaves differently based on environment"""
    if env == "prod":
        logger.info("🔴 Production mode - read-only operations")
        return {"mode": "read-only", "destructive": False}
    else:
        logger.info("🟢 Development mode - full access")
        return {"mode": "full-access", "destructive": True}


def test_conditional_fixture(conditional_setup, env):
    """Test with environment-dependent behavior"""
    logger.info(f"🌍 Testing in {env} with mode: {conditional_setup['mode']}")
    if env == "prod":
        assert conditional_setup["destructive"] is False
    else:
        assert conditional_setup["destructive"] is True


# ============================================================================
# FIXTURE STACKING - Multiple levels
# ============================================================================

@pytest.fixture
def level_one():
    """First level fixture"""
    logger.info("1️⃣  Level 1 fixture setup")
    yield "level_1_data"
    logger.info("1️⃣  Level 1 fixture teardown")


@pytest.fixture
def level_two(level_one):
    """Second level fixture depending on first"""
    logger.info(f"2️⃣  Level 2 fixture setup (has {level_one})")
    yield f"level_2_data_with_{level_one}"
    logger.info("2️⃣  Level 2 fixture teardown")


@pytest.fixture
def level_three(level_two):
    """Third level fixture"""
    logger.info(f"3️⃣  Level 3 fixture setup (has {level_two})")
    yield f"level_3_data_with_{level_two}"
    logger.info("3️⃣  Level 3 fixture teardown")


def test_fixture_stacking(level_three):
    """Test with nested fixture dependencies"""
    logger.info(f"🔗 Using stacked fixture: {level_three}")
    assert "level_1" in level_three
    assert "level_2" in level_three
    assert "level_3" in level_three


# ============================================================================
# PARAMETRIZED FIXTURE WITH IDs
# ============================================================================

@pytest.fixture(params=[
    pytest.param({"db": "mysql", "port": 3306}, id="mysql"),
    pytest.param({"db": "postgres", "port": 5432}, id="postgres"),
    pytest.param({"db": "mongodb", "port": 27017}, id="mongodb")
])
def database_config(request):
    """Parametrized fixture with custom IDs"""
    config = request.param
    logger.info(f"💾 Database config: {config['db']} on port {config['port']}")
    return config


def test_database_config(database_config):
    """Test that runs for each database configuration"""
    logger.info(f"🔌 Testing with {database_config['db']}")
    assert "db" in database_config
    assert "port" in database_config


# ============================================================================
# USING BUILT-IN FIXTURES
# ============================================================================

def test_tmp_path(tmp_path):
    """Test using built-in tmp_path fixture"""
    logger.info(f"📁 Temporary path: {tmp_path}")
    
    # Create a file in temp directory
    test_file = tmp_path / "test.txt"
    test_file.write_text("Hello pytest!")
    
    assert test_file.read_text() == "Hello pytest!"
    assert test_file.exists()


def test_capsys(capsys):
    """Test using built-in capsys fixture for capturing stdout/stderr"""
    print("Standard output")
    logger.info("This goes to logging")
    print("More output", file=__import__('sys').stderr)
    
    captured = capsys.readouterr()
    logger.info(f"📤 Captured stdout: {repr(captured.out)}")
    logger.info(f"📤 Captured stderr: {repr(captured.err)}")
    
    assert "Standard output" in captured.out


def test_monkeypatch(monkeypatch):
    """Test using built-in monkeypatch fixture"""
    logger.info("🐵 Using monkeypatch to modify behavior")
    
    # Monkeypatch a function
    def mock_function():
        return "mocked value"
    
    import os
    monkeypatch.setattr(os, "getcwd", mock_function)
    
    result = os.getcwd()
    logger.info(f"📝 Monkeypatched result: {result}")
    assert result == "mocked value"


# ============================================================================
# CLASS-LEVEL FIXTURES
# ============================================================================

@pytest.fixture(scope="class")
def class_level_resource():
    """Fixture scoped to test class"""
    logger.info("🏫 CLASS FIXTURE: Setup for entire test class")
    resource = {"shared": "data", "counter": 0}
    yield resource
    logger.info(f"🏫 CLASS FIXTURE: Teardown (counter was {resource['counter']})")


@pytest.mark.usefixtures("class_level_resource")
class TestWithClassFixture:
    """Test class using class-scoped fixture via usefixtures"""
    
    def test_class_fixture_one(self, class_level_resource):
        logger.info("📝 Test 1 in class")
        class_level_resource["counter"] += 1
        assert class_level_resource["shared"] == "data"
    
    def test_class_fixture_two(self, class_level_resource):
        logger.info("📝 Test 2 in class (counter should be 1)")
        class_level_resource["counter"] += 1
        assert class_level_resource["counter"] == 2
    
    def test_class_fixture_three(self, class_level_resource):
        logger.info("📝 Test 3 in class (counter should be 2)")
        assert class_level_resource["counter"] == 2


# ============================================================================
# COMBINING FIXTURES AND PARAMETRIZE
# ============================================================================

@pytest.mark.parametrize("operation,a,b,expected", [
    ("add", 2, 3, 5),
    ("subtract", 5, 3, 2),
    ("multiply", 4, 5, 20)
])
def test_parametrize_with_fixtures(operation, a, b, expected, function_fixture):
    """Test combining parametrize with fixtures"""
    logger.info(f"🧮 Operation: {operation}({a}, {b}) = {expected}")
    logger.info(f"📊 Also using fixture: {function_fixture}")
    
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    else:
        result = a * b
    
    assert result == expected
    assert function_fixture is not None


# ============================================================================
# FIXTURE WITH FINALIZER
# ============================================================================

@pytest.fixture
def fixture_with_finalizer(request):
    """Fixture using request.addfinalizer for cleanup"""
    logger.info("🎬 Setup with finalizer")
    resource = {"status": "initialized"}
    
    def cleanup():
        logger.info("🎬 Finalizer cleanup executed")
        resource["status"] = "cleaned"
    
    request.addfinalizer(cleanup)
    return resource


def test_finalizer(fixture_with_finalizer):
    """Test using fixture with finalizer"""
    logger.info(f"📊 Resource status: {fixture_with_finalizer['status']}")
    assert fixture_with_finalizer["status"] == "initialized"