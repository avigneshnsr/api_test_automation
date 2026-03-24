import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_response_status_codes():
    """Test: Validate different status codes"""

    # Valid request - should return 200
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    print("✓ Valid request: 200 OK")

    # Invalid ID - should return 404
    response = requests.get(f"{BASE_URL}/posts/999999")
    assert response.status_code == 404
    print("✓ Invalid ID: 404 Not Found")

    # Create new post - should return 201
    response = requests.post(f"{BASE_URL}/posts", json={"title": "test"})
    assert response.status_code == 201
    print("✓ Create request: 201 Created")


def test_response_time():
    """Test: Validate response time is acceptable"""
    response = requests.get(f"{BASE_URL}/posts")

    response_time = response.elapsed.total_seconds()
    print(f"\nResponse time: {response_time} seconds")

    # Assert response time is less than 2 seconds
    assert response_time < 2.0, f"Response too slow: {response_time}s"

    print("✓ Response time acceptable!")


def test_response_content_type():
    """Test: Validate response content type"""
    response = requests.get(f"{BASE_URL}/posts/1")

    content_type = response.headers.get('Content-Type')
    print(f"\nContent-Type: {content_type}")

    assert 'application/json' in content_type
    print("✓ Content type is JSON!")


def test_response_structure():
    """Test: Validate response has expected fields"""
    response = requests.get(f"{BASE_URL}/posts/1")
    post = response.json()

    # Check all required fields exist
    required_fields = ['userId', 'id', 'title', 'body']

    for field in required_fields:
        assert field in post, f"Missing field: {field}"
        print(f"✓ Field '{field}' exists")

    # Check data types
    assert isinstance(post['userId'], int), "userId should be integer"
    assert isinstance(post['id'], int), "id should be integer"
    assert isinstance(post['title'], str), "title should be string"
    assert isinstance(post['body'], str), "body should be string"

    print("✓ All fields have correct types!")


import json
from jsonschema import validate, ValidationError


def test_json_schema_validation():
    """Test: Validate response against JSON schema"""

    # Load schema
    with open('test_data/post_schema.json', 'r') as f:
        schema = json.load(f)

    # Get API response
    response = requests.get(f"{BASE_URL}/posts/1")
    post = response.json()

    # Validate against schema
    try:
        validate(instance=post, schema=schema)
        print("✓ Response matches schema!")
    except ValidationError as e:
        print(f"✗ Schema validation failed: {e}")
        raise


def test_data_values():
    """Test: Validate actual data values"""
    response = requests.get(f"{BASE_URL}/posts/1")
    post = response.json()

    # Validate userId is in valid range
    assert 1 <= post['userId'] <= 10, "userId should be between 1-10"

    # Validate title is not empty
    assert len(post['title']) > 0, "Title should not be empty"

    # Validate body is not empty
    assert len(post['body']) > 0, "Body should not be empty"

    # Validate title length
    assert len(post['title']) <= 200, "Title too long"

    print("✓ All data values are valid!")


def test_list_response():
    """Test: Validate list response"""
    response = requests.get(f"{BASE_URL}/posts")
    posts = response.json()

    # Check it's a list
    assert isinstance(posts, list), "Response should be a list"

    # Check list is not empty
    assert len(posts) > 0, "Posts list should not be empty"

    # Check each item in list
    for post in posts[:5]:  # Check first 5
        assert 'id' in post
        assert 'title' in post
        assert isinstance(post['id'], int)

    print(f"✓ Validated {len(posts)} posts in list!")