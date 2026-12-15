# API Testing – QA Test Report

## 1. Project Overview
This project tests the JSONPlaceholder REST API using Python, Pytest, and Requests. The objective is to verify API functionality, response status codes, response data, and error handling.

## 2. Testing Scope
The following API operations and scenarios were tested:
- Retrieve all posts.
- Retrieve a single post.
- Verify invalid post IDs.
- Create a new post.
- Filter posts by user ID.
- Retrieve comments for a post.
- Retrieve users and validate user details.
- Retrieve todos and validate completion status.
- Update a post using PATCH.
- Delete a post.
- Verify invalid routes and error responses.
- Verify empty search results.

## 3. Tools and Environment
- Programming Language: Python 3.14
- Testing Framework: Pytest 9.2.0
- HTTP Library: Requests
- API: JSONPlaceholder
- Response Time Threshold: 10,000 ms

## 4. Test Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 12 |
| Passed | 12 |
| Failed | 0 |
| Skipped | 0 |
| Execution Time | 5.98 seconds |

**Overall Result: PASS**

## 5. Defect Summary
No test failures were observed during the completed test execution.

## 6. Risks and Limitations
- JSONPlaceholder is a simulated API and does not permanently save create, update, or delete operations.
- API response times may vary depending on network conditions.
- Authentication, security, and performance under heavy load were not covered.
- The response time threshold used in this project is 10 seconds and is not a production SLA.

## 7. Release Recommendation
The API passed all 12 executed test cases. It is suitable for demonstration within the tested scope. Further security, performance, and integration testing is recommended before production use.

## 8. Conclusion
This project demonstrates API testing using Python, Pytest, and Requests. It validates successful responses, error handling, response data, and basic CRUD operations.
