import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "chess_tournament_secret_key")

    # Use DATABASE_URL when deploying (e.g. a hosted Postgres). Without it we
    # fall back to a local SQLite file. Note: on hosts with an ephemeral disk
    # (Render free tier, PythonAnywhere redeploys, Railway, etc.) a SQLite file
    # inside the project folder is wiped/restored on every restart, which is
    # what makes "deleted" tournaments reappear. Set DATABASE_URL there.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///" + os.path.join(BASE_DIR, "database", "tournament.db"),
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
