"""
Day 1: Basic API Testing
Testing GET requests
"""
import requests


def test_get_all_posts():
    """Test: Get all posts"""
    # Make API call
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    # Print response
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response Time: {response.elapsed.total_seconds()} seconds")
    print(f"Number of posts: {len(response.json())}")

    # Assertions (tests)
    assert response.status_code == 200, "Expected status 200"
    assert len(response.json()) > 0, "Expected posts to exist"

    print("✓ Test Passed!")


def test_get_single_post():
    """Test: Get single post by ID"""
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)

    # Get response data as JSON
    post = response.json()

    print(f"\nPost Title: {post['title']}")
    print(f"Post Body: {post['body'][:50]}...")

    # Assertions
    assert response.status_code == 200
    assert post['id'] == 1
    assert 'title' in post
    assert 'body' in post

    print("✓ Test Passed!")


if __name__ == "__main__":
    print("=" * 60)
    print("Running API Tests")
    print("=" * 60)

    test_get_all_posts()
    test_get_single_post()

    print("\n" + "=" * 60)
    print("All Tests Completed!")
    print("=" * 60)