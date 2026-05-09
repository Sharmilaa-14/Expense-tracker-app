from flask import Flask, render_template
from flask_migrate import Migrate
from flask_cors import CORS
from config import Config
from models import db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    Migrate(app, db)
    CORS(app)

    # Register blueprints
    from routes.expense import expense_bp
    app.register_blueprint(expense_bp, url_prefix='/api')

    # Frontend route
    @app.route('/')
    def index():
        return render_template('index.html')

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
