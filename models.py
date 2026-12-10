from dataclasses import dataclass


@dataclass
class Author:
    id: int
    name: str
    email: str


@dataclass
class Post:
    id: int
    title: str
    content: str
    author_id: int


authors = [
    Author(1, "Shruti", "shruti@example.com"),
    Author(2, "Rahul", "rahul@example.com")
]

posts = [
    Post(1, "Welcome Post", "Welcome to my blog!", 1)
]