import pytest
from app import app
from models import posts, authors, Post


@pytest.fixture
def client():
    app.config["TESTING"] = True

    posts.clear()
    posts.append(
        Post(1, "Welcome Post", "Welcome to my blog!", 1)
    )

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_posts(client):
    query = """
    {
        posts {
            id
            title
            content
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query}
    )

    assert response.status_code == 200
    assert response.json["data"]["posts"][0]["title"] == "Welcome Post"


def test_get_authors(client):
    query = """
    {
        authors {
            id
            name
            email
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query}
    )

    assert response.status_code == 200
    assert len(response.json["data"]["authors"]) == 2


def test_create_post(client):
    mutation = """
    mutation {
        createPost(
            title: "New Blog"
            content: "This is a new post"
            authorId: 1
        ) {
            message
            post {
                id
                title
            }
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": mutation},
        headers={"Authorization": "Bearer secret-token"}
    )

    assert response.status_code == 200
    assert response.json["data"]["createPost"]["message"] == "Post created successfully"


def test_create_post_without_authentication(client):
    mutation = """
    mutation {
        createPost(
            title: "New Blog"
            content: "Test content"
            authorId: 1
        ) {
            message
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": mutation}
    )

    assert "errors" in response.json


def test_invalid_author(client):
    mutation = """
    mutation {
        createPost(
            title: "New Blog"
            content: "Test content"
            authorId: 99
        ) {
            message
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": mutation},
        headers={"Authorization": "Bearer secret-token"}
    )

    assert "errors" in response.json


def test_missing_query(client):
    response = client.post("/graphql", json={})
    assert response.status_code == 400