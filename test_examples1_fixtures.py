import pytest
import logging

logger = logging.getLogger(__name__)
logger.info("=" * 80)
logger.info("📂 LOADING: test_examples1_fixtures.py")
logger.info("=" * 80)


class TestFixtureScopes:
    """Tests demonstrating different fixture scopes"""
    
    def test_session_fixture(self, session_fixture):
        """Test using session-scoped fixture"""
        logger.info(f"Test received session data: {session_fixture}")
        assert session_fixture["session_id"] == "12345"
    
    def test_module_fixture(self, module_fixture):
        """Test using module-scoped fixture"""
        logger.info(f"Test received module data: {module_fixture}")
        assert module_fixture["module_name"] == "test_module"
    
    def test_class_fixture(self, class_fixture):
        """Test using class-scoped fixture"""
        logger.info(f"Test received class data: {class_fixture}")
        assert class_fixture["class_name"] == "TestClass"
    
    def test_function_fixture(self, function_fixture):
        """Test using function-scoped fixture"""
        logger.info(f"Test received function data: {function_fixture}")
        assert function_fixture["test_data"] == [1, 2, 3]


def test_multiple_fixtures(session_fixture, module_fixture, function_fixture):
    """Test using multiple fixtures at once"""
    logger.info("🎯 Test with multiple fixtures")
    logger.info(f"Session: {session_fixture}")
    logger.info(f"Module: {module_fixture}")
    logger.info(f"Function: {function_fixture}")
    assert all([session_fixture, module_fixture, function_fixture])


def test_dependent_fixtures(api_client):
    """Test using fixture with dependencies"""
    logger.info(f"🔗 Test with dependent fixtures: {api_client}")
    assert api_client["client"] == "RestAPI"
    assert api_client["db"]["connection"] == "established"


def test_sample_data(sample_data):
    """Test using sample data fixture"""
    logger.info(f"📊 Working with sample data: {len(sample_data)} keys")
    assert len(sample_data["users"]) == 3
    assert sample_data["prices"][0] == 10.99


def test_mock_api(mock_api_response):
    """Test using mock API response"""
    logger.info(f"🌐 Testing mock API: status {mock_api_response['status']}")
    assert mock_api_response["status"] == 200
    assert mock_api_response["data"]["id"] == 1


def test_temp_file(temp_file):
    """Test using temporary file fixture"""
    logger.info(f"📄 Testing with temp file: {temp_file}")
    content = temp_file.read_text()
    assert content == "Test content"
    assert temp_file.exists()


def test_environment_fixture(env):
    """Test using environment fixture from CLI"""
    logger.info(f"🌍 Running in environment: {env}")
    assert env in ["dev", "staging", "prod"]


def test_check_environment(check_environment):
    """Test that validates environment"""
    logger.info(f"✅ Environment validated: {check_environment}")
    assert check_environment is not None