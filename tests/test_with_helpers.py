import pytest
import sys

sys.path.append('.')

from utils.api_helper import APIHelper

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture
def api():
    """Create API helper instance"""
    return APIHelper(BASE_URL)


def test_get_with_helper(api):
    """Test: GET request using helper"""
    response = api.get("/posts/1")

    # Validate using helper methods
    api.validate_status_code(response, 200)
    api.validate_response_time(response, max_time=2.0)

    # Print response
    api.print_response(response)

    # Additional assertions
    post = response.json()
    assert 'title' in post

    print("✓ Test passed with helper!")


def test_post_with_helper(api):
    """Test: POST request using helper"""
    new_post = {
        "title": "Helper Test",
        "body": "Testing with helper class",
        "userId": 1
    }

    response = api.post("/posts", data=new_post)

    api.validate_status_code(response, 201)
    api.print_response(response)

    created_post = response.json()
    assert created_post['title'] == new_post['title']

    print("✓ POST test passed with helper!")


def test_full_crud_with_helper(api):
    """Test: Complete CRUD cycle with helper"""

    # CREATE
    new_post = {"title": "CRUD Test", "body": "Testing", "userId": 1}
    response = api.post("/posts", data=new_post)
    api.validate_status_code(response, 201)
    post_id = response.json()['id']
    print(f"✓ Created post {post_id}")

    # READ
    response = api.get(f"/posts/{post_id}")
    if response.status_code == 404:
        print("⚠️ Resource not persisted (expected for mock API)")
    else:
        assert response.status_code == 200
        print(f"✓ Read post {post_id}")

    # UPDATE
    updated = {"title": "Updated", "body": "Changed", "userId": 1}
    response = api.put(f"/posts/{post_id}", data=updated)
    api.validate_status_code(response, 200)
    print(f"✓ Updated post {post_id}")

    # DELETE
    response = api.delete(f"/posts/{post_id}")
    api.validate_status_code(response, 200)
    print(f"✓ Deleted post {post_id}")
