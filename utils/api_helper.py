import requests
import json


class APIHelper:
    """Helper class for API operations"""

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint, params=None, headers=None):
        """Make GET request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params, headers=headers)
        return response

    def post(self, endpoint, data=None, headers=None):
        """Make POST request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, json=data, headers=headers)
        return response

    def put(self, endpoint, data=None, headers=None):
        """Make PUT request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, json=data, headers=headers)
        return response

    def delete(self, endpoint, headers=None):
        """Make DELETE request"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url, headers=headers)
        return response

    def validate_status_code(self, response, expected_code):
        """Validate response status code"""
        assert response.status_code == expected_code, \
            f"Expected {expected_code}, got {response.status_code}"
        return True

    def validate_response_time(self, response, max_time=2.0):
        """Validate response time"""
        response_time = response.elapsed.total_seconds()
        assert response_time < max_time, \
            f"Response too slow: {response_time}s (max: {max_time}s)"
        return True

    def validate_json_schema(self, response, schema):
        """Validate response against JSON schema"""
        from jsonschema import validate
        validate(instance=response.json(), schema=schema)
        return True

    def print_response(self, response):
        """Pretty print response"""
        print(f"\nStatus: {response.status_code}")
        print(f"Time: {response.elapsed.total_seconds()}s")
        print(f"Response: {json.dumps(response.json(), indent=2)[:200]}...")
