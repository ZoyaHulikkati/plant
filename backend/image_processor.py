"""
backend/image_processor.py
---------------------------
Handles image validation and preprocessing for the Plant Disease Detection app.

Responsibilities:
  - Validate uploaded file type (JPG, JPEG, PNG)
  - Validate file size (max 10 MB)
  - Load and resize image to 224×224 (MobileNetV2 input size)
  - Normalize pixel values to [0.0, 1.0]
  - Convert to NumPy array for model inference
"""

import os
import numpy as np
from PIL import Image
import io

# Allowed file extensions
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

# Maximum upload size: 10 MB
MAX_FILE_SIZE_MB = 10
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024

# Target image size for MobileNetV2
TARGET_SIZE = (224, 224)


def allowed_file(filename: str) -> bool:
    """
    Check if the uploaded file has an allowed extension.

    Args:
        filename: The original filename from the upload.

    Returns:
        True if the file extension is in ALLOWED_EXTENSIONS, False otherwise.
    """
    if '.' not in filename:
        return False
    ext = filename.rsplit('.', 1)[1].lower()
    return ext in ALLOWED_EXTENSIONS


def validate_image(file_storage) -> tuple:
    """
    Validate the uploaded FileStorage object.

    Args:
        file_storage: Werkzeug FileStorage object from request.files.

    Returns:
        (is_valid: bool, error_message: str or None)
    """
    # Check filename
    if not file_storage or file_storage.filename == '':
        return False, "No file selected."

    if not allowed_file(file_storage.filename):
        return False, f"Invalid file type. Allowed types: {', '.join(ALLOWED_EXTENSIONS).upper()}."

    # Check file size by reading into memory
    file_storage.seek(0, os.SEEK_END)
    file_size = file_storage.tell()
    file_storage.seek(0)  # Reset to beginning

    if file_size > MAX_FILE_SIZE_BYTES:
        return False, f"File too large. Maximum allowed size is {MAX_FILE_SIZE_MB} MB."

    # Try opening as a valid image
    try:
        file_storage.seek(0)
        img = Image.open(file_storage)
        img.verify()  # Raises if corrupt
        file_storage.seek(0)
    except Exception:
        return False, "Uploaded file is not a valid image."

    return True, None


def preprocess_image(file_storage) -> np.ndarray:
    """
    Load, resize, and normalize an image from a FileStorage object.

    Processing pipeline:
      1. Open with Pillow
      2. Convert to RGB (handles RGBA, grayscale, palette images)
      3. Resize to TARGET_SIZE (224×224) using LANCZOS resampling
      4. Convert to NumPy float32 array
      5. Normalize pixel values to [0.0, 1.0]

    Args:
        file_storage: Werkzeug FileStorage object.

    Returns:
        np.ndarray of shape (224, 224, 3), dtype float32, values in [0.0, 1.0].
    """
    file_storage.seek(0)
    image_bytes = file_storage.read()

    # Open with Pillow
    img = Image.open(io.BytesIO(image_bytes))

    # Convert to RGB (handles RGBA transparency, grayscale, palette modes)
    img = img.convert('RGB')

    # Resize to model input size
    img = img.resize(TARGET_SIZE, Image.LANCZOS)

    # Convert to NumPy array
    img_array = np.array(img, dtype=np.float32)

    # Normalize to [0, 1]
    img_array = img_array / 255.0

    return img_array


def save_upload(file_storage, upload_dir: str) -> str:
    """
    Save the uploaded file to the uploads directory.

    Args:
        file_storage: Werkzeug FileStorage object.
        upload_dir:   Absolute path to the uploads folder.

    Returns:
        The saved filename (with unique prefix to avoid conflicts).
    """
    import uuid
    from werkzeug.utils import secure_filename

    os.makedirs(upload_dir, exist_ok=True)

    # Generate a unique filename to avoid overwrites
    ext = file_storage.filename.rsplit('.', 1)[-1].lower()
    unique_name = f"{uuid.uuid4().hex[:12]}_{secure_filename(file_storage.filename)}"

    save_path = os.path.join(upload_dir, unique_name)
    file_storage.seek(0)
    file_storage.save(save_path)

    return unique_name
