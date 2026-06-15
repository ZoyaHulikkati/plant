"""
backend/routes.py
-----------------
Flask Blueprint defining all REST API routes.

Routes:
  GET  /health                  - API health check
  POST /predict                 - Upload image and get disease prediction
  GET  /dashboard/stats         - Aggregated statistics for the dashboard
  GET  /uploads/<filename>      - Serve uploaded images
"""

import os
from flask import (
    Blueprint, request, jsonify, current_app, send_from_directory
)

from backend.image_processor import (
    validate_image, preprocess_image, save_upload
)
from backend.model_loader import predict as model_predict
from backend.db import save_prediction, get_stats, get_recent

# Create a Flask Blueprint for all API routes
api_bp = Blueprint('api', __name__)


# ── GET /health ────────────────────────────────────────────────────────────────

@api_bp.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint.
    Returns a simple JSON response confirming the server is alive.
    """
    return jsonify({
        'status': 'ok',
        'message': 'Plant Disease Detection API is running.',
        'version': '1.0.0',
    }), 200


# ── POST /predict ──────────────────────────────────────────────────────────────

@api_bp.route('/predict', methods=['POST'])
def predict():
    """
    Predict plant disease from an uploaded image.

    Expects:
        Multipart form-data with field 'file' containing JPG/JPEG/PNG image.

    Returns:
        200 JSON: Prediction result with disease info, confidence, remedies.
        400 JSON: Validation error message.
        500 JSON: Internal server error.
    """
    # ── 1. Check that a file was uploaded ─────────────────────────────────────
    if 'file' not in request.files:
        return jsonify({'error': 'No file field in request. Send file as "file".'}), 400

    file = request.files['file']

    # ── 2. Validate the image ─────────────────────────────────────────────────
    is_valid, error_msg = validate_image(file)
    if not is_valid:
        return jsonify({'error': error_msg}), 400

    try:
        # ── 3. Save the upload to disk ────────────────────────────────────────
        upload_dir = current_app.config['UPLOAD_FOLDER']
        saved_name = save_upload(file, upload_dir)

        # ── 4. Preprocess the image for the model ─────────────────────────────
        file.seek(0)
        img_array = preprocess_image(file)

        # ── 5. Run prediction ─────────────────────────────────────────────────
        result = model_predict(img_array)

        # ── 6. Store prediction in the database ───────────────────────────────
        save_prediction(
            filename       = saved_name,
            predicted_class= result['predicted_class'],
            display_name   = result['display_name'],
            plant_name     = result['plant_name'],
            confidence     = result['confidence'],
            is_healthy     = result['is_healthy'],
            severity       = result['severity'],
        )

        # ── 7. Build response payload ─────────────────────────────────────────
        response = {
            'success':        True,
            'filename':       saved_name,
            'predicted_class':result['predicted_class'],
            'display_name':   result['display_name'],
            'plant_name':     result['plant_name'],
            'confidence':     result['confidence'],
            'is_healthy':     result['is_healthy'],
            'severity':       result['severity'],
            'description':    result['description'],
            'remedies':       result['remedies'],
            'top3':           result['top3'],
        }
        return jsonify(response), 200

    except Exception as e:
        current_app.logger.error(f"Prediction error: {e}", exc_info=True)
        return jsonify({'error': f'Internal server error: {str(e)}'}), 500


# ── GET /dashboard/stats ───────────────────────────────────────────────────────

@api_bp.route('/dashboard/stats', methods=['GET'])
def dashboard_stats():
    """
    Return aggregated statistics for the dashboard view.

    Returns:
        200 JSON: total_predictions, healthy_count, diseased_count,
                  disease_frequency, plant_distribution, recent predictions.
    """
    try:
        stats = get_stats()
        return jsonify(stats), 200
    except Exception as e:
        current_app.logger.error(f"Dashboard stats error: {e}", exc_info=True)
        return jsonify({'error': str(e)}), 500


# ── GET /uploads/<filename> ────────────────────────────────────────────────────

@api_bp.route('/uploads/<path:filename>', methods=['GET'])
def uploaded_file(filename):
    """
    Serve an uploaded image from the uploads directory.

    Args:
        filename: The stored filename (with UUID prefix).
    """
    upload_dir = current_app.config['UPLOAD_FOLDER']
    return send_from_directory(upload_dir, filename)
