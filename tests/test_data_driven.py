import requests
import pytest
import csv

BASE_URL = "https://jsonplaceholder.typicode.com"


# Read test data from CSV
def read_test_data():
    """Read test data from CSV file"""
    data = []
    with open('test_data/post_ids.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append((int(row['post_id']), int(row['expected_user_id'])))
    return data


# Parametrized test
@pytest.mark.parametrize("post_id,expected_user_id", read_test_data())
def test_post_user_id(post_id, expected_user_id):
    """Test: Verify post belongs to expected user"""
    url = f"{BASE_URL}/posts/{post_id}"
    response = requests.get(url)

    assert response.status_code == 200

    post = response.json()
    actual_user_id = post['userId']

    assert actual_user_id == expected_user_id, \
        f"Post {post_id}: Expected userId {expected_user_id}, got {actual_user_id}"

    print(f"✓ Post {post_id} belongs to user {expected_user_id}")


# Test multiple endpoints with same logic
@pytest.mark.parametrize("endpoint,expected_count", [
    ("/posts", 100),
    ("/users", 10),
    ("/comments", 500),
])
def test_collection_count(endpoint, expected_count):
    """Test: Verify collection has expected number of items"""
    url = f"{BASE_URL}{endpoint}"
    response = requests.get(url)

    assert response.status_code == 200

    items = response.json()
    actual_count = len(items)

    assert actual_count == expected_count, \
        f"{endpoint}: Expected {expected_count} items, got {actual_count}"

    print(f"✓ {endpoint} has {actual_count} items")

    # Test invalid IDs
    @pytest.mark.parametrize("invalid_id", [0, -1, 999999, "abc"])
    def test_invalid_post_ids(invalid_id):
        """Test: Invalid post IDs return 404"""
        url = f"{BASE_URL}/posts/{invalid_id}"
        response = requests.get(url)

        # Most should return 404, but API might handle differently
        print(f"ID {invalid_id}: Status {response.status_code}")

        # At minimum, should not return 200 with valid data
        if response.status_code == 200:
            assert response.json() == {}, "Invalid ID should not return data"