import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_create_post():
    """Test: Create new post using POST"""
    url = f"{BASE_URL}/posts"

    # Data to send
    new_post = {
        "title": "My Test Post",
        "body": "This is a test post created by automation",
        "userId": 1
    }

    # Make POST request
    response = requests.post(url, json=new_post)

    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {response.json()}")

    # Assertions
    assert response.status_code == 201, "Expected status 201 for POST"

    # Get response data
    created_post = response.json()
    assert created_post['title'] == new_post['title']
    assert created_post['body'] == new_post['body']
    assert created_post['userId'] == new_post['userId']
    assert 'id' in created_post, "Response should have ID"

    print(f"✓ Post created with ID: {created_post['id']}")


def test_update_post():
    """Test: Update existing post using PUT"""
    url = f"{BASE_URL}/posts/1"

    # Updated data
    updated_post = {
        "id": 1,
        "title": "Updated Title",
        "body": "This post has been updated",
        "userId": 1
    }

    # Make PUT request
    response = requests.put(url, json=updated_post)

    print(f"\nStatus Code: {response.status_code}")
    print(f"Updated Post: {response.json()}")

    # Assertions
    assert response.status_code == 200

    result = response.json()
    assert result['title'] == updated_post['title']
    assert result['body'] == updated_post['body']

    print("✓ Post updated successfully!")


def test_partial_update_post():
    """Test: Partial update using PATCH"""
    url = f"{BASE_URL}/posts/1"

    # Only update title
    partial_update = {
        "title": "Only Title Changed"
    }

    # Make PATCH request
    response = requests.patch(url, json=partial_update)

    print(f"\nStatus Code: {response.status_code}")
    print(f"Patched Post: {response.json()}")

    # Assertions
    assert response.status_code == 200
    assert response.json()['title'] == partial_update['title']

    print("✓ Post partially updated!")


def test_delete_post():
    """Test: Delete post using DELETE"""
    url = f"{BASE_URL}/posts/1"

    # Make DELETE request
    response = requests.delete(url)

    print(f"\nStatus Code: {response.status_code}")

    # Assertions
    assert response.status_code == 200

    print("✓ Post deleted successfully!")



    def test_with_headers():
        """Test: API call with custom headers"""
        url = f"{BASE_URL}/posts/1"

        # Custom headers
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "API-Test-Automation/1.0"
        }

        response = requests.get(url, headers=headers)

        print(f"\nRequest Headers: {headers}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Status: {response.status_code}")

        assert response.status_code == 200
        print("✓ Headers test passed!")