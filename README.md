# PlantGuard AI — Plant Disease Detection

A full-stack web application that uses deep learning (MobileNetV2) to detect plant diseases from leaf images.

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the application
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
zoya2/
├── app.py                    # Flask application entry point
├── requirements.txt          # Python dependencies
│
├── backend/
│   ├── routes.py             # REST API endpoints
│   ├── model_loader.py       # ML model & prediction engine
│   ├── image_processor.py    # Image validation & preprocessing
│   └── db.py                 # SQLite database operations
│
├── model/
│   ├── class_labels.py       # 38 disease classes with metadata
│   ├── train_model.py        # Training script (for real dataset)
│   └── model.h5              # Saved model (auto-created on first run)
│
├── database/
│   └── plant_disease.db      # SQLite DB (auto-created)
│
├── static/
│   ├── css/style.css         # Stylesheet (dark/light theme)
│   ├── js/app.js             # Frontend JavaScript
│   └── uploads/              # Uploaded images
│
└── templates/
    └── index.html            # Main SPA template
```

---

## 🌿 Supported Plants (38 Classes)

Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Bell Pepper,
Potato, Raspberry, Soybean, Squash, Strawberry, Tomato

---

## 🧠 Model Details

- **Architecture:** MobileNetV2 (ImageNet pre-trained)
- **Classes:** 38 (PlantVillage dataset)
- **Input Size:** 224 × 224 pixels
- **Demo Mode:** Auto-generates model on first run using colour analysis heuristics
- **Trained Mode:** 95%+ accuracy after training on PlantVillage dataset

### Train on the Real Dataset

1. Download the PlantVillage dataset from [Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
2. Extract to `data/PlantVillage/`
3. Run:
   ```bash
   python model/train_model.py --epochs 15 --data-dir data/PlantVillage
   ```

---

## 🔌 REST API

| Method | Endpoint             | Description                    |
|--------|----------------------|--------------------------------|
| GET    | `/health`            | API health check               |
| POST   | `/predict`           | Upload image & get prediction  |
| GET    | `/dashboard/stats`   | Aggregated statistics          |

### POST /predict

```bash
curl -X POST http://localhost:5000/predict \
     -F "file=@leaf.jpg"
```

**Response:**
```json
{
  "success": true,
  "display_name": "Tomato Early Blight",
  "plant_name": "Tomato",
  "confidence": 87.3,
  "is_healthy": false,
  "severity": "Medium",
  "description": "...",
  "remedies": ["...", "..."],
  "top3": [...]
}
```

---

## ✨ Features

- 🔍 **AI Plant Disease Diagnosis** — Detects 38 disease/healthy classes
- 🖱️ **Drag & Drop Upload** — With live image preview
- 📊 **Dashboard** — Charts, stats, and prediction history
- 🌙 **Dark / Light Mode** — Saved to localStorage
- 📱 **Responsive Design** — Mobile-friendly
- 🗃️ **SQLite Database** — All predictions stored automatically

---

*Built with Flask · TensorFlow · Chart.js · SQLite*
