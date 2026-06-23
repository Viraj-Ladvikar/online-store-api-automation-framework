import pytest
import requests

# Import base URL and API endpoints
from routes.Routes import Routes

# Import utility class to read data from config.ini
from utils.ConfigReader import ReadConfig

# Python logging module
import logging
import os


# Create absolute path for log file
# Example:
# OnlineStoreAPI/log/test_logging.log
LOG_FILE = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),   # current file location
        '..',                        # move one level up
        'logs',                       # log folder
        'test_logging.log'
    )
)

# Configure logging settings
logging.basicConfig(

    # Log file location
    filename=LOG_FILE,

    # Capture all logs from DEBUG level and above
    level=logging.DEBUG,

    # Log message format
    format='%(asctime)s | %(name)s | %(levelname)s | %(message)s',

    # Append logs instead of overwriting
    filemode='a'
)

# Create logger object
logger = logging.getLogger()


# =====================================================
# Utility Method
# Purpose:
# Log complete Request and Response details
# =====================================================

def log_request_response(response: requests.Response):

    # Get request object from response
    req = response.request

    # Log request information
    logger.info(f"Request Method: {req.method}")
    logger.info(f"Request URL: {req.url}")

    # Log request body if available
    if req.body:
        logger.info(f"Request Body: {req.body}")

    # Log response status code
    logger.info(f"Response Status Code: {response.status_code}")

    # Log response headers
    logger.info(f"Response Headers: {response.headers}")

    # Try to log JSON response
    try:
        logger.info(f"Response Body(JSON): {response.json()}")

    # If response is not JSON then log plain text
    except Exception:
        logger.info(f"Response Body(Text): {response.text}")


# =====================================================
# Pytest Fixture
# Purpose:
# Execute before test class execution
# Provides:
#   1. Base URL
#   2. Config Reader
#   3. Request/Response Logging
# =====================================================

@pytest.fixture(scope="class")
def setup():

    # Save original request method
    original_request = requests.Session.request

    # Create wrapper around request method
    def custom_request(self, method, url, **kwargs):

        # Send actual API request
        response = original_request(self, method, url, **kwargs)

        # Log request and response details
        log_request_response(response)

        # Return actual response to test case
        return response

    # Monkey patch requests library
    # Every API request will pass through custom_request()
    requests.Session.request = custom_request

    # Provide common data to test classes
    yield {

        # Base URL
        "base_url": Routes.BASE_URL,

        # Config Reader utility
        "config": ReadConfig
    }

    # Cleanup section (optional)
    # Restore original request method after execution
    requests.Session.request = original_request