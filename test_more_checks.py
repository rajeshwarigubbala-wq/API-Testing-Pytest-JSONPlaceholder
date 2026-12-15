"""Your checks. Delete the skip line when a check is ready. Add more from api-test-ideas.md."""
import pytest

def test_filter_posts_by_user_1(api):
    response = api.get("/posts", params={"userId": 1})
    api.assert_fast(response)

    assert response.status_code == 200

    posts = response.json()

    assert len(posts) == 10
    assert all(post["userId"] == 1 for post in posts)



def test_comments_on_post_1(api):
    response = api.get("/posts/1/comments")
    api.assert_fast(response)

    assert response.status_code == 200

    comments = response.json()

    assert len(comments) == 5
    assert all(comment["postId"] == 1 for comment in comments)
    assert all("@" in comment["email"] for comment in comments)

def test_list_users(api):
    response = api.get("/users")
    api.assert_fast(response)
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 10
    assert all("lat" in u["address"]["geo"] and "lng" in u["address"]["geo"] for u in users)


def test_todos_of_user_1(api):
    response = api.get("/todos", params={"userId": 1})
    api.assert_fast(response)
    assert response.status_code == 200
    todos = response.json()
    assert len(todos) == 20
    assert all(todo["userId"] == 1 for todo in todos)
    assert all(isinstance(todo["completed"], bool) for todo in todos)


def test_patch_post_1_changes_only_the_title(api):
    original = api.get("/posts/1").json()
    response = api.patch("/posts/1", json={"title": "Updated title"})
    api.assert_fast(response)
    assert response.status_code == 200
    updated = response.json()
    assert updated["title"] == "Updated title"
    assert updated["body"] == original["body"]
    assert updated["userId"] == original["userId"]


def test_delete_post_1(api):
    response = api.delete("/posts/1")
    api.assert_fast(response)
    assert response.status_code == 200
    assert response.json() == {}


def test_bad_id_and_unknown_route_return_404(api):
    response1 = api.get("/posts/abc")
    response2 = api.get("/postz")
    assert response1.status_code == 404
    assert response2.status_code == 404


def test_filter_with_no_match_returns_an_empty_list(api):
    response = api.get("/posts", params={"userId": 9999})
    api.assert_fast(response)
    assert response.status_code == 200
    assert response.json() == []