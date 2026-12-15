# API Testing Project – Python, Pytest & Requests

## Project Overview
This project performs API testing on the JSONPlaceholder public REST API using Python, Pytest, and Requests.

## Tools Used
- Python 3.14
- Pytest
- Requests
- JSONPlaceholder REST API

## Setup Instructions

```bash
python -m pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -v
```

## Test Results

**Execution Summary:**
- Total Test Cases: 12
- Passed: 12
- Failed: 0
- Skipped: 0
- Execution Time: 5.98 seconds

## Test Scenarios Covered

1. Retrieve all posts.
2. Verify post details.
3. Check invalid post ID.
4. Create a new post.
5. Filter posts by user ID.
6. Retrieve comments for a post.
7. Verify user details and geographical fields.
8. Retrieve todos for a user.
9. Update a post using PATCH.
10. Delete a post.
11. Verify invalid IDs and unknown routes.
12. Check empty search results.

## Project Structure

- `conftest.py` – API fixture and common configuration.
- `tests/test_posts.py` – Basic API test cases.
- `tests/test_more_checks.py` – Additional API test cases.
- `requirements.txt` – Required Python packages.

## Limitations

JSONPlaceholder is a simulated testing API. POST, PATCH, and DELETE operations simulate changes and do not permanently modify server data.

## Conclusion

Successfully executed 12 API test cases with 100% pass results. The project validates API status codes, response data, filtering, CRUD operations, and error handling.