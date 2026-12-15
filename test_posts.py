"""Four finished checks on JSONPlaceholder posts. Use them as the pattern for yours."""
EXPECTED_POST_KEYS = {"userId", "id", "title", "body"}


def test_list_posts_returns_100_posts(api):
    response = api.get("/posts")
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    posts = response.json()
    assert len(posts) == 100
    assert all(set(post) == EXPECTED_POST_KEYS for post in posts)
    api.assert_fast(response)


def test_get_post_1_has_the_right_fields(api):
    response = api.get("/posts/1")
    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"]
    assert isinstance(post["body"], str) and post["body"]
    api.assert_fast(response)


def test_unknown_post_returns_404_and_an_empty_object(api):
    response = api.get("/posts/101")
    assert response.status_code == 404
    assert response.json() == {}
    api.assert_fast(response)


def test_create_post_returns_201_and_echoes_the_body(api):
    payload = {"title": "Exam week checklist", "body": "Sleep, water, past papers.", "userId": 1}
    response = api.post("/posts", json=payload)
    assert response.status_code == 201
    created = response.json()
    assert created["id"] == 101  # JSONPlaceholder fakes the save: nothing is stored
    for key, value in payload.items():
        assert created[key] == value
    api.assert_fast(response)
