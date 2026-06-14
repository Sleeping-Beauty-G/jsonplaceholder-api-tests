import pytest


class TestPosts:

    def test_get_posts(self, session, base_url):
        response = session.get(f"{base_url}/posts")

        assert response.status_code == 200

        data = response.json()

        assert isinstance(data, list)
        assert len(data) > 0

        first_post = data[0]

        assert "userId" in first_post
        assert "id" in first_post
        assert "title" in first_post
        assert "body" in first_post

    @pytest.mark.parametrize("post_id", [1, 2, 3])
    def test_get_single_post(self, session, base_url, post_id):
        response = session.get(f"{base_url}/posts/{post_id}")

        assert response.status_code == 200

        data = response.json()

        assert data["id"] == post_id
        assert "title" in data
        assert "body" in data
        assert "userId" in data

    def test_get_nonexistent_post(self, session, base_url):
        response = session.get(f"{base_url}/posts/9999")

        assert response.status_code == 404

        data = response.json()

        assert data == {}

    @pytest.mark.parametrize(
        "payload",
        [
            {
                "title": "Test title 1",
                "body": "Test body 1",
                "userId": 1,
            },
            {
                "title": "Test title 2",
                "body": "Test body 2",
                "userId": 2,
            },
        ],
    )
    def test_create_post(self, session, base_url, payload):
        response = session.post(
            f"{base_url}/posts",
            json=payload,
        )

        assert response.status_code == 201

        data = response.json()

        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]
        assert "id" in data

    def test_update_post(self, session, base_url):
        payload = {
            "id": 1,
            "title": "Updated title",
            "body": "Updated body",
            "userId": 1,
        }

        response = session.put(
            f"{base_url}/posts/1",
            json=payload,
        )

        assert response.status_code == 200

        data = response.json()

        assert data["id"] == payload["id"]
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    def test_delete_post(self, session, base_url):
        response = session.delete(f"{base_url}/posts/1")

        assert response.status_code == 200

        data = response.json()

        assert data == {}