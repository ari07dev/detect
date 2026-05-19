import math


class WalkingAnalyzer:

    def __init__(self):

        self.previous_left_ankle = None
        self.previous_right_ankle = None

        self.step_count = 0

        self.walking_state = "standing"

    def calculate_distance(self, p1, p2):

        return math.sqrt(
            (p1[0] - p2[0]) ** 2 +
            (p1[1] - p2[1]) ** 2
        )

    def analyze(self, keypoints):

        # ---------------------------------------
        # MOVENET ANKLE KEYPOINTS
        # ---------------------------------------

        left_ankle = keypoints[15]
        right_ankle = keypoints[16]

        left_y, left_x, left_conf = left_ankle
        right_y, right_x, right_conf = right_ankle

        current_left = (left_x, left_y)
        current_right = (right_x, right_y)

        # ---------------------------------------
        # FIRST FRAME
        # ---------------------------------------

        if self.previous_left_ankle is None:

            self.previous_left_ankle = current_left
            self.previous_right_ankle = current_right

            return {
                "action": "standing",
                "steps": self.step_count
            }

        # ---------------------------------------
        # ANKLE MOVEMENT
        # ---------------------------------------

        left_distance = self.calculate_distance(
            current_left,
            self.previous_left_ankle
        )

        right_distance = self.calculate_distance(
            current_right,
            self.previous_right_ankle
        )

        movement = (left_distance + right_distance) / 2

        # ---------------------------------------
        # WALKING THRESHOLD
        # ---------------------------------------

        if movement > 0.015:

            self.walking_state = "walking"

            self.step_count += 1

        else:

            self.walking_state = "standing"

        # ---------------------------------------
        # UPDATE PREVIOUS
        # ---------------------------------------

        self.previous_left_ankle = current_left
        self.previous_right_ankle = current_right

        return {
            "action": self.walking_state,
            "steps": self.step_count
        }