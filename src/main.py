import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, render_template
from src.database import db
from src.routes.inventory_routes import inventory_bp

def create_app():
    app = Flask(__name__, static_folder='./static', template_folder='./static')
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    app.register_blueprint(inventory_bp)

    @app.route('/')
    def index():
        return render_template('index.html')

    return app

app = create_app()

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
