"""A tiny Flask service: the thing the pipeline lints, tests, builds and deploys."""

import os

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return jsonify(
            message="Hello from tekton-python-demo, (pipeline demo)",
            # Set by the Deployment, so you can see which build is live.
            version=os.environ.get("APP_VERSION", "dev"),
        )

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
