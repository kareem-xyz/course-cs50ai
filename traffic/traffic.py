import cv2 as cv
import numpy as np
import os
import sys
import tensorflow as tf


from sklearn.model_selection import train_test_split

EPOCHS = 20
IMG_WIDTH = 30
IMG_HEIGHT = 30
NUM_CATEGORIES = 43
TEST_SIZE = 0.4


def main():

    # Check command-line arguments
    if len(sys.argv) not in [2, 3]:
        sys.exit("Usage: python traffic.py data_directory [model.h5]")

    # Get image arrays and labels for all image files
    images, labels = load_data(sys.argv[1])

    # Split data into training and testing sets
    labels = tf.keras.utils.to_categorical(labels)
    x_train, x_test, y_train, y_test = train_test_split(
        np.array(images), np.array(labels), test_size=TEST_SIZE
    )

    # Get a compiled neural network
    model = get_model()

    # Fit model on training data
    model.fit(x_train, y_train, epochs=EPOCHS)

    # Evaluate neural network performance
    model.evaluate(x_test,  y_test, verbose=2)

    # Save model to file
    if len(sys.argv) == 3:
        filename = sys.argv[2]
        model.save(filename)
        print(f"Model saved to {filename}.")


def load_data(data_dir):
    """
    Load image data from directory `data_dir`.

    Assume `data_dir` has one directory named after each category, numbered
    0 through NUM_CATEGORIES - 1. Inside each category directory will be some
    number of image files.

    Return tuple `(images, labels)`. `images` should be a list of all
    of the images in the data directory, where each image is formatted as a
    numpy ndarray with dimensions IMG_WIDTH x IMG_HEIGHT x 3. `labels` should
    be a list of integer labels, representing the categories for each of the
    corresponding `images`.
    """
    # // open dir, loop through provided num cat, images one by one into array
    contents = os.listdir(data_dir)
    images, labels = [], []
    
    if not contents:
        print("Error: The folder is empty. Structure must be folders for each category and files inside.")
        return (images, labels)
    
    if len(contents) < NUM_CATEGORIES:
        print(
            f"Error: Expected at least {NUM_CATEGORIES} category folders, but found {len(contents)}.")
        return (images, labels)
    
    # Read only up to desired categories
    for folder_name in range(NUM_CATEGORIES):
        folder_path = os.path.join(data_dir, str(folder_name))
        files = os.listdir(folder_path)     
        for file_name in files:
            file_path = os.path.join(folder_path, str(file_name))
            img = cv.imread(file_path)
            if img.size >= 0:
                
                ##
                # FIXME: Only Resizing for now. Will test smoothing and edge detection later on.
                ##
                img = cv.resize(img, (IMG_WIDTH, IMG_HEIGHT))
                images.append(img)
                labels.append(int(folder_name))    
    print(set(labels))    
    return (images, labels)


def get_model():
    """
    Returns a compiled convolutional neural network model. Assume that the
    `input_shape` of the first layer is `(IMG_WIDTH, IMG_HEIGHT, 3)`.
    The output layer should have `NUM_CATEGORIES` units, one for each category.
    """
    # Fitting the model
    model = tf.keras.Sequential()

    model.add(tf.keras.Input(shape=(IMG_WIDTH, IMG_HEIGHT, 3)))

    # Convoluution and MaxPooling Layers. Filters increse gradually
    model.add(tf.keras.layers.Conv2D(32, (3, 3), activation="relu", padding="same"))
    model.add(tf.keras.layers.Conv2D(32, (3, 3), activation="relu", padding="same"))
    model.add(tf.keras.layers.MaxPooling2D(2, 2))

    model.add(tf.keras.layers.Conv2D(64, (3, 3), activation="relu", padding="same"))
    model.add(tf.keras.layers.Conv2D(64, (3, 3), activation="relu", padding="same"))
    model.add(tf.keras.layers.MaxPooling2D(2, 2))

    model.add(tf.keras.layers.Conv2D(128, (3, 3), activation="relu"))

    # GlobalMaxPooling is preferred over Flatten
    model.add(tf.keras.layers.GlobalMaxPooling2D())
    model.add(tf.keras.layers.Dropout(0.4))  # Dropout determined after several testing

    # Output layer
    model.add(tf.keras.layers.Dense(NUM_CATEGORIES, activation="softmax"))

    # Compile the model
    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
    
    return model


if __name__ == "__main__":
    main()
