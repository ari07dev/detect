import tensorflow as tf
import numpy as np


class MoveNetPoseEstimator:

    def __init__(self):

        self.interpreter = tf.lite.Interpreter(
            model_path='models/movenet_thunder.tflite'
        )

        self.interpreter.allocate_tensors()

        self.input_details = self.interpreter.get_input_details()

        self.output_details = self.interpreter.get_output_details()

    def estimate_pose(self, frame):

        # ---------------------------------------
        # PREPROCESS IMAGE
        # ---------------------------------------

        image = frame.copy()

        image = tf.image.resize_with_pad(
            np.expand_dims(image, axis=0),
            256,
            256
        )

        input_image = tf.cast(
            image,
            dtype=tf.uint8
        )

        # ---------------------------------------
        # MODEL INFERENCE
        # ---------------------------------------

        self.interpreter.set_tensor(
            self.input_details[0]['index'],
            np.array(input_image)
        )

        self.interpreter.invoke()

        keypoints = self.interpreter.get_tensor(
            self.output_details[0]['index']
        )

        return keypoints