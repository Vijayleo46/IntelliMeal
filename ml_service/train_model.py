"""
Script to train the food classification model using Food-101 dataset
Run this after setting up the environment and downloading the dataset
"""
import tensorflow as tf
import tensorflow_datasets as tfds
import os
from pathlib import Path

# Model configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 5
MODEL_DIR = Path(__file__).parent / 'models'
MODEL_DIR.mkdir(exist_ok=True)
MODEL_PATH = MODEL_DIR / 'food_classifier.h5'


def preprocess(img, label):
    """Preprocess images for training"""
    img = tf.image.resize(img, (IMG_SIZE, IMG_SIZE)) / 255.0
    return img, label


def build_model(num_classes=101):
    """Build the transfer learning model"""
    # Use MobileNetV2 as base (lightweight, good for mobile later)
    base = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        include_top=False,
        weights='imagenet',
        pooling='avg'
    )
    
    # Freeze base layers for transfer learning
    base.trainable = False
    
    # Build model
    inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    x = base(inputs, training=False)
    x = tf.keras.layers.Dense(256, activation='relu')(x)
    x = tf.keras.layers.Dropout(0.5)(x)
    outputs = tf.keras.layers.Dense(num_classes, activation='softmax')(x)
    
    model = tf.keras.Model(inputs, outputs)
    return model


def train():
    """Train the model"""
    print("Loading Food-101 dataset...")
    try:
        (ds_train, ds_val), ds_info = tfds.load(
            'food101',
            split=['train', 'validation'],
            with_info=True,
            as_supervised=True,
            shuffle_files=True
        )
        
        num_classes = ds_info.features['label'].num_classes
        print(f"Number of classes: {num_classes}")
        
        # Preprocess datasets
        train = ds_train.map(preprocess, num_parallel_calls=tf.data.AUTOTUNE)
        train = train.shuffle(1000).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
        
        val = ds_val.map(preprocess, num_parallel_calls=tf.data.AUTOTUNE)
        val = val.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)
        
        # Build model
        print("Building model...")
        model = build_model(num_classes)
        
        # Compile
        model.compile(
            optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        # Callbacks
        callbacks = [
            tf.keras.callbacks.ModelCheckpoint(
                str(MODEL_PATH),
                save_best_only=True,
                monitor='val_accuracy',
                mode='max'
            ),
            tf.keras.callbacks.EarlyStopping(
                monitor='val_accuracy',
                patience=3,
                restore_best_weights=True
            )
        ]
        
        # Train
        print("Training model...")
        history = model.fit(
            train,
            validation_data=val,
            epochs=EPOCHS,
            callbacks=callbacks,
            verbose=1
        )
        
        print(f"Model saved to {MODEL_PATH}")
        print(f"Final validation accuracy: {max(history.history['val_accuracy']):.4f}")
        
    except Exception as e:
        print(f"Error during training: {e}")
        print("\nNote: Food-101 dataset needs to be downloaded first.")
        print("TensorFlow Datasets will download it automatically on first run.")
        print("This may take some time and requires internet connection.")


if __name__ == '__main__':
    train()

