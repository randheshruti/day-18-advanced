from flask import Flask, request, jsonify
from schema import schema

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "GraphQL API is running",
        "endpoint": "/graphql"
    })


@app.route("/graphql", methods=["GET", "POST"])
def graphql_api():

    if request.method == "GET":
        query = request.args.get("query")
        variables = None
    else:
        data = request.get_json(silent=True) or {}
        query = data.get("query")
        variables = data.get("variables")

    if not query:
        return jsonify({"error": "GraphQL query is required"}), 400

    result = schema.execute(
        query,
        variable_values=variables,
        context=request
    )

    response = {}

    if result.data is not None:
        response["data"] = result.data

    if result.errors:
        response["errors"] = [
            {"message": str(error)}
            for error in result.errors
        ]

    status = 400 if result.errors else 200

    return jsonify(response), status


if __name__ == "__main__":
    app.run(debug=True)