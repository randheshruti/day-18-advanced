# Flask GraphQL API

## Project Description

This project implements a GraphQL API using Python Flask
and Graphene.

It allows users to view posts and authors and create
new blog posts using GraphQL mutations.

## Technologies Used

- Python
- Flask
- Graphene
- GraphQL
- Pytest

## Features

1. GraphQL API endpoint
2. Post and Author type definitions
3. Query to view all posts
4. Query to view all authors
5. Query to view a single post
6. Mutation to create posts
7. Authentication check for mutations
8. Automated API testing

## API Endpoint

POST /graphql

## Authentication

Use this demo authorization header:

Authorization: Bearer secret-token

## GraphQL Queries

- View all posts
- View all authors
- View a single post

## GraphQL Mutation

- Create a new post
- Check authentication
- Validate author details

## Testing

Pytest is used to test queries, mutations,
authentication and invalid requests.

## Run Project

1. Install requirements:

   pip install -r requirements.txt

2. Start application:

   python app.py

3. Open:

   http://127.0.0.1:5000

## Author

Student Project