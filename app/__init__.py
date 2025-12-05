from flask import Flask

from .extensions import db, alembic, celery_init_app
from .tasks import debug_task

def create_app():
    app = Flask(__name__)
    app.config.from_prefixed_env()

    db.init_app(app)
    alembic.init_app(app)

    celery_init_app(app)

    return app