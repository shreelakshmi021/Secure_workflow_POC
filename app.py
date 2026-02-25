from flask import Flask
from config import Config
from extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    
    migrate.init_app(app, db)
    import models

    # -------- Home route (so browser doesn't show Not Found) --------
    @app.route("/")
    def home():
        return "Secure Workflow API is running 🚀"

    # -------- Register Blueprints --------
    from routes.transaction_routes import transaction_bp
    from routes.approval_routes import approval_bp
    from routes.signing_routes import signing_bp

    app.register_blueprint(transaction_bp, url_prefix="/api")
    app.register_blueprint(approval_bp, url_prefix="/api")
    app.register_blueprint(signing_bp, url_prefix="/api")

    print("\n====== REGISTERED ROUTES ======")
    for rule in app.url_map.iter_rules():
        print(rule)
    print("================================\n")


    return app


app = create_app()
from extensions import db

with app.app_context():
    db.create_all()



if __name__ == "__main__":
    app.run(debug=True, port = 5000)
