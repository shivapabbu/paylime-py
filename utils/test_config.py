"""
Test Configuration
Centralized configuration for test environment
"""
import os


class TestConfig:
    """Test configuration class"""
    
    # Base URLs for different environments
    URLS = {
        "development": "http://localhost:3000",
        "staging": "https://staging.paylime.com",
        "production": "https://lcs-dev.web.boeing.com",
    }
    
    # Timeouts (in milliseconds)
    TIMEOUTS = {
        "navigation": 30000,
        "element": 10000,
        "api": 15000,
    }
    
    # Test data
    TEST_DATA = {
        "default_wait_time": 2000,
        "screenshot_path": "test-results/screenshots",
        "video_path": "test-results/videos",
    }
    
    # Browser settings
    BROWSER = {
        "viewport": {
            "width": 1920,
            "height": 1080,
        },
        "user_agent": "Paylime Test Framework",
    }


def get_base_url() -> str:
    """Get environment-specific URL"""
    env = os.getenv("ENVIRONMENT", "development")
    return TestConfig.URLS.get(env, TestConfig.URLS["development"])

