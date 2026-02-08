from flask import Flask, redirect, url_for
from config import Config
from extensions import mongo, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # initialize extensions
    mongo.init_app(app)
    jwt.init_app(app)

    # register blueprints
    from routes.auth_routes import auth_bp
    from routes.dashboard_routes import dashboard_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)

    # home page → login page
    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)