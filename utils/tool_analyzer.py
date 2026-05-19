class ToolInteractionAnalyzer:

    def analyze(self, detections):

        industrial_tools = []

        valid_classes = [
            'person'
        ]

        for detection in detections:

            label = detection['label']

            if label in valid_classes:
                industrial_tools.append(label)

        return industrial_tools