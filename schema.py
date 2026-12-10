import graphene
from models import Author, Post, authors, posts


class AuthorType(graphene.ObjectType):
    id = graphene.Int()
    name = graphene.String()
    email = graphene.String()


class PostType(graphene.ObjectType):
    id = graphene.Int()
    title = graphene.String()
    content = graphene.String()
    author = graphene.Field(AuthorType)

    def resolve_author(self, info):
        return next(
            (a for a in authors if a.id == self.author_id),
            None
        )


class Query(graphene.ObjectType):
    posts = graphene.List(PostType)
    authors = graphene.List(AuthorType)
    post = graphene.Field(PostType, id=graphene.Int(required=True))

    def resolve_posts(root, info):
        return posts

    def resolve_authors(root, info):
        return authors

    def resolve_post(root, info, id):
        return next((p for p in posts if p.id == id), None)


class CreatePost(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
        content = graphene.String(required=True)
        author_id = graphene.Int(required=True)

    post = graphene.Field(PostType)
    message = graphene.String()

    def mutate(self, info, title, content, author_id):

        token = info.context.headers.get("Authorization", "")

        if token != "Bearer secret-token":
            raise Exception("Authentication required")

        title = title.strip()
        content = content.strip()

        if not title or not content:
            raise Exception("Title and content cannot be empty")

        author = next(
            (a for a in authors if a.id == author_id),
            None
        )

        if author is None:
            raise Exception("Author not found")

        new_post = Post(
            id=max((p.id for p in posts), default=0) + 1,
            title=title,
            content=content,
            author_id=author_id
        )

        posts.append(new_post)

        return CreatePost(
            post=new_post,
            message="Post created successfully"
        )


class Mutation(graphene.ObjectType):
    create_post = CreatePost.Field()


schema = graphene.Schema(
    query=Query,
    mutation=Mutation
)