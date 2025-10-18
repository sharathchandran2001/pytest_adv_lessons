import pytest
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================================
# FIXTURES - Different Scopes
# ============================================================================

@pytest.fixture(scope="session")
def session_fixture():
    """Session scope - runs once per test session"""
    logger.info("🔵 SESSION FIXTURE: Setup (runs once for all tests)")
    data = {"session_id": "12345", "db_connection": "active"}
    yield data
    logger.info("🔵 SESSION FIXTURE: Teardown")


@pytest.fixture(scope="module")
def module_fixture():
    """Module scope - runs once per test file"""
    logger.info("🟢 MODULE FIXTURE: Setup (runs once per test file)")
    data = {"module_name": "test_module"}
    yield data
    logger.info("🟢 MODULE FIXTURE: Teardown")


@pytest.fixture(scope="class")
def class_fixture():
    """Class scope - runs once per test class"""
    logger.info("🟡 CLASS FIXTURE: Setup (runs once per test class)")
    data = {"class_name": "TestClass"}
    yield data
    logger.info("🟡 CLASS FIXTURE: Teardown")


@pytest.fixture(scope="function")
def function_fixture():
    """Function scope (default) - runs for each test function"""
    logger.info("🟠 FUNCTION FIXTURE: Setup (runs for each test)")
    data = {"test_data": [1, 2, 3]}
    yield data
    logger.info("🟠 FUNCTION FIXTURE: Teardown")


# ============================================================================
# AUTOUSE FIXTURES - Automatically applied
# ============================================================================

@pytest.fixture(autouse=True, scope="function")
def log_test_start_end(request):
    """Automatically runs before/after each test"""
    test_name = request.node.name
    logger.info(f"▶️  Starting test: {test_name}")
    yield
    logger.info(f"✅ Finished test: {test_name}")


# ============================================================================
# PARAMETRIZED FIXTURES
# ============================================================================

@pytest.fixture(params=["chrome", "firefox", "safari"])
def browser(request):
    """Parametrized fixture - test runs once for each parameter"""
    logger.info(f"🌐 Browser fixture with: {request.param}")
    return request.param


@pytest.fixture(params=[
    {"user": "admin", "role": "admin"},
    {"user": "guest", "role": "guest"}
])
def user_credentials(request):
    """Parametrized fixture with dictionaries"""
    logger.info(f"👤 User credentials: {request.param['user']}")
    return request.param


# ============================================================================
# FIXTURES WITH DEPENDENCIES
# ============================================================================

@pytest.fixture
def database_connection(session_fixture):
    """Fixture that depends on another fixture"""
    logger.info(f"💾 Database connection using session: {session_fixture['session_id']}")
    return {"connection": "established", "session": session_fixture}


@pytest.fixture
def api_client(database_connection):
    """Fixture with nested dependencies"""
    logger.info(f"🔌 API client created with DB: {database_connection['connection']}")
    return {"client": "RestAPI", "db": database_connection}


# ============================================================================
# CUSTOM MARKERS
# ============================================================================

def pytest_configure(config):
    """Register custom markers"""
    config.addinivalue_line(
        "markers", "smoke: Mark test as smoke test"
    )
    config.addinivalue_line(
        "markers", "slow: Mark test as slow running"
    )
    config.addinivalue_line(
        "markers", "integration: Mark test as integration test"
    )
    config.addinivalue_line(
        "markers", "unit: Mark test as unit test"
    )
    config.addinivalue_line(
        "markers", "api: Mark test as API test"
    )
    config.addinivalue_line(
        "markers", "database: Mark test requiring database"
    )
    config.addinivalue_line(
        "markers", "critical: Mark test as critical path"
    )
    logger.info("📋 Custom markers registered")


# ============================================================================
# HOOKS - Test execution customization
# ============================================================================

def pytest_collection_modifyitems(config, items):
    """Modify test items after collection"""
    logger.info(f"📦 Collected {len(items)} test items")
    
    # Add skip marker to slow tests if --fast flag is used
    if config.getoption("--fast", default=False):
        skip_slow = pytest.mark.skip(reason="Skipped in fast mode")
        for item in items:
            if "slow" in item.keywords:
                item.add_marker(skip_slow)
                logger.info(f"⏩ Skipping slow test: {item.name}")


def pytest_runtest_setup(item):
    """Called before each test setup"""
    logger.info(f"🔧 Setup phase for: {item.name}")


def pytest_runtest_teardown(item):
    """Called after each test teardown"""
    logger.info(f"🧹 Teardown phase for: {item.name}")


def pytest_runtest_makereport(item, call):
    """Called after each test phase (setup, call, teardown)"""
    if call.when == "call":
        logger.info(f"📊 Test result for {item.name}: {call.excinfo is None and 'PASSED' or 'FAILED'}")


# ============================================================================
# COMMAND LINE OPTIONS
# ============================================================================

def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--fast",
        action="store_true",
        default=False,
        help="Skip slow tests"
    )
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests against (dev, staging, prod)"
    )
    logger.info("⚙️  Custom command line options added")


@pytest.fixture
def env(request):
    """Fixture to get environment from command line"""
    return request.config.getoption("--env")


# ============================================================================
# FIXTURES FOR SPECIFIC USE CASES
# ============================================================================

@pytest.fixture
def sample_data():
    """Fixture providing sample test data"""
    logger.info("📄 Loading sample data")
    return {
        "users": ["Alice", "Bob", "Charlie"],
        "products": ["Widget", "Gadget", "Doohickey"],
        "prices": [10.99, 20.50, 5.00]
    }


@pytest.fixture
def mock_api_response():
    """Fixture providing mock API response"""
    logger.info("🎭 Creating mock API response")
    return {
        "status": 200,
        "data": {"id": 1, "name": "Test Item"},
        "message": "Success"
    }


@pytest.fixture
def temp_file(tmp_path):
    """Fixture creating a temporary file"""
    logger.info(f"📝 Creating temp file in: {tmp_path}")
    file_path = tmp_path / "test_file.txt"
    file_path.write_text("Test content")
    yield file_path
    logger.info("🗑️  Cleaning up temp file")


# ============================================================================
# SKIP/XFAIL CONDITIONS
# ============================================================================

@pytest.fixture
def check_environment(env):
    """Fixture that can skip tests based on environment"""
    if env == "prod":
        pytest.skip("Cannot run destructive tests in production")
    logger.info(f"✓ Environment check passed: {env}")
    return env