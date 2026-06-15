"""
app.py
------
Main entry point for the Plant Disease Detection Flask application.

Run with:
    python app.py

Then open: http://localhost:5000

Configuration:
  - Flask debug mode ON (development)
  - Max upload size: 10 MB
  - CORS enabled for all origins
  - SQLite database auto-initialised on startup
  - Uploads stored in: static/uploads/
"""

import os
import sys
from flask import Flask, render_template
from flask_cors import CORS

# ── Ensure project root is on the Python path ──────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# ── Import application modules ─────────────────────────────────────────────────
from backend.routes import api_bp
from backend.db import init_db


def create_app() -> Flask:
    """
    Application factory function.
    Creates, configures, and returns the Flask application instance.
    """
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, 'templates'),
        static_folder=os.path.join(BASE_DIR, 'static'),
    )

    # ── Configuration ──────────────────────────────────────────────────────────
    app.config['SECRET_KEY']       = 'plant-disease-detector-secret-2024'
    app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024   # 10 MB max upload
    app.config['UPLOAD_FOLDER']    = os.path.join(BASE_DIR, 'static', 'uploads')

    # ── CORS — allow all origins (for development) ─────────────────────────────
    CORS(app)

    # ── Register Blueprints ────────────────────────────────────────────────────
    app.register_blueprint(api_bp)

    # ── Ensure required directories exist ─────────────────────────────────────
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, 'database'), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, 'model'), exist_ok=True)

    # ── Initialise Database ────────────────────────────────────────────────────
    with app.app_context():
        init_db()

    # ── Main page route ────────────────────────────────────────────────────────
    @app.route('/')
    def index():
        """Serve the main single-page application."""
        return render_template('index.html')

    # ── 413 Error handler (file too large) ────────────────────────────────────
    @app.errorhandler(413)
    def request_entity_too_large(error):
        from flask import jsonify
        return jsonify({'error': 'File too large. Maximum size is 10 MB.'}), 413

    return app


# ── Application entry point ────────────────────────────────────────────────────
if __name__ == '__main__':
    print("\n" + "="*60)
    print("  [*] Plant Disease Detection - Starting Server")
    print("="*60)
    print("  URL: http://localhost:5000")
    print("  API: http://localhost:5000/health")
    print("  Press Ctrl+C to stop")
    print("="*60 + "\n")

    app = create_app()

    # Warm up the model (skipped if TensorFlow not available — uses color analysis instead)
    try:
        from backend.model_loader import get_model
        model = get_model()
        if model is not None:
            print("[STARTUP] ML model loaded. OK")
        else:
            print("[STARTUP] TensorFlow not available - running in Color-Analysis mode. OK")
    except Exception as e:
        print(f"[STARTUP] Model note: {e}. Color-analysis mode active.")

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=False,   # Disable reloader to avoid double model loading
    )
