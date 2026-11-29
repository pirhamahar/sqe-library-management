from pathlib import Path

from flask import render_template
from jinja2 import FileSystemLoader

from api.app import create_app


def create_web_app():
    app = create_app()
    template_dir = Path(__file__).parent / "templates"

    app.jinja_loader = FileSystemLoader(str(template_dir))

    @app.route("/")
    def index():
        return render_template("index.html")

    return app


app = create_web_app()


if __name__ == "__main__":
    app.run(debug=True)
