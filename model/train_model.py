"""
model/train_model.py
---------------------
Training script for the Plant Disease Detection model.

This script trains a MobileNetV2-based classifier on the PlantVillage dataset
and saves the trained model as model/model.h5.

Dataset Setup:
  1. Download the PlantVillage dataset from Kaggle:
     https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset
  2. Extract to: data/PlantVillage/  (38 class subdirectories)
  3. Run: python model/train_model.py

Expected accuracy after training: ~95%+

Usage:
  python model/train_model.py
  python model/train_model.py --epochs 20 --batch-size 32 --data-dir data/PlantVillage
"""

import os
import sys
import argparse

# ── CLI Arguments ──────────────────────────────────────────────────────────────
def parse_args():
    parser = argparse.ArgumentParser(description='Train Plant Disease Detection Model')
    parser.add_argument('--data-dir',   type=str, default='data/PlantVillage',
                        help='Path to PlantVillage dataset root directory')
    parser.add_argument('--epochs',     type=int, default=15,
                        help='Number of training epochs (default: 15)')
    parser.add_argument('--batch-size', type=int, default=32,
                        help='Training batch size (default: 32)')
    parser.add_argument('--img-size',   type=int, default=224,
                        help='Input image size (default: 224)')
    parser.add_argument('--output',     type=str, default='model/model.h5',
                        help='Output path for saved model')
    return parser.parse_args()


def train(data_dir, epochs, batch_size, img_size, output_path):
    """Main training function."""
    import numpy as np
    import tensorflow as tf
    from tensorflow import keras

    print(f"\n{'='*60}")
    print("  Plant Disease Detection — Model Training")
    print(f"{'='*60}")
    print(f"  Data directory  : {data_dir}")
    print(f"  Epochs          : {epochs}")
    print(f"  Batch size      : {batch_size}")
    print(f"  Image size      : {img_size}×{img_size}")
    print(f"  Output path     : {output_path}")
    print(f"{'='*60}\n")

    # ── 1. Validate dataset directory ──────────────────────────────────────────
    if not os.path.exists(data_dir):
        print(f"ERROR: Dataset directory '{data_dir}' not found.")
        print("Please download PlantVillage from Kaggle and extract it.")
        sys.exit(1)

    # ── 2. Data Augmentation Pipeline ─────────────────────────────────────────
    data_augmentation = keras.Sequential([
        keras.layers.RandomFlip("horizontal_and_vertical"),
        keras.layers.RandomRotation(0.2),
        keras.layers.RandomZoom(0.15),
        keras.layers.RandomBrightness(0.1),
        keras.layers.RandomContrast(0.1),
    ], name="data_augmentation")

    # ── 3. Load Dataset ────────────────────────────────────────────────────────
    print("Loading dataset …")
    train_ds = keras.utils.image_dataset_from_directory(
        data_dir,
        image_size=(img_size, img_size),
        batch_size=batch_size,
        subset='training',
        validation_split=0.2,
        seed=42,
        label_mode='categorical',
    )
    val_ds = keras.utils.image_dataset_from_directory(
        data_dir,
        image_size=(img_size, img_size),
        batch_size=batch_size,
        subset='validation',
        validation_split=0.2,
        seed=42,
        label_mode='categorical',
    )
    num_classes = len(train_ds.class_names)
    print(f"Found {num_classes} classes: {train_ds.class_names[:5]} …")

    # ── 4. Preprocessing & Performance ────────────────────────────────────────
    AUTOTUNE = tf.data.AUTOTUNE

    def preprocess(x, y):
        x = tf.cast(x, tf.float32) / 255.0   # Normalize to [0, 1]
        return x, y

    train_ds = (
        train_ds
        .map(preprocess, num_parallel_calls=AUTOTUNE)
        .map(lambda x, y: (data_augmentation(x, training=True), y), num_parallel_calls=AUTOTUNE)
        .cache()
        .shuffle(1000)
        .prefetch(AUTOTUNE)
    )
    val_ds = (
        val_ds
        .map(preprocess, num_parallel_calls=AUTOTUNE)
        .cache()
        .prefetch(AUTOTUNE)
    )

    # ── 5. Build Model (Transfer Learning) ────────────────────────────────────
    print("\nBuilding MobileNetV2 transfer learning model …")
    base_model = keras.applications.MobileNetV2(
        input_shape=(img_size, img_size, 3),
        include_top=False,
        weights='imagenet',
    )
    base_model.trainable = False   # Phase 1: freeze base

    inputs     = keras.Input(shape=(img_size, img_size, 3))
    x          = base_model(inputs, training=False)
    x          = keras.layers.GlobalAveragePooling2D()(x)
    x          = keras.layers.BatchNormalization()(x)
    x          = keras.layers.Dense(256, activation='relu')(x)
    x          = keras.layers.Dropout(0.4)(x)
    outputs    = keras.layers.Dense(num_classes, activation='softmax')(x)
    model      = keras.Model(inputs, outputs, name='plant_disease_detector')

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-3),
        loss='categorical_crossentropy',
        metrics=['accuracy'],
    )
    model.summary()

    # ── 6. Phase 1: Train custom head ─────────────────────────────────────────
    print(f"\n[Phase 1] Training classification head for {min(epochs, 5)} epochs …")
    callbacks = [
        keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True, monitor='val_accuracy'),
        keras.callbacks.ReduceLROnPlateau(factor=0.5, patience=3, monitor='val_loss'),
        keras.callbacks.ModelCheckpoint(output_path, save_best_only=True, monitor='val_accuracy'),
    ]
    model.fit(train_ds, validation_data=val_ds,
              epochs=min(epochs, 5), callbacks=callbacks)

    # ── 7. Phase 2: Fine-tune top layers of base model ────────────────────────
    if epochs > 5:
        print(f"\n[Phase 2] Fine-tuning top 30 layers of MobileNetV2 for {epochs - 5} more epochs …")
        base_model.trainable = True
        for layer in base_model.layers[:-30]:
            layer.trainable = False

        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=1e-4),   # Lower LR for fine-tuning
            loss='categorical_crossentropy',
            metrics=['accuracy'],
        )
        model.fit(train_ds, validation_data=val_ds,
                  epochs=epochs - 5, callbacks=callbacks)

    # ── 8. Save final model ────────────────────────────────────────────────────
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    model.save(output_path)
    print(f"\n✅ Model saved to: {output_path}")

    # ── 9. Final evaluation ────────────────────────────────────────────────────
    print("\nEvaluating on validation set …")
    loss, acc = model.evaluate(val_ds, verbose=1)
    print(f"\n  Validation Loss     : {loss:.4f}")
    print(f"  Validation Accuracy : {acc * 100:.2f}%")
    print("\nTraining complete! Run 'python app.py' to start the web application.")


if __name__ == '__main__':
    args = parse_args()
    train(
        data_dir    = args.data_dir,
        epochs      = args.epochs,
        batch_size  = args.batch_size,
        img_size    = args.img_size,
        output_path = args.output,
    )
