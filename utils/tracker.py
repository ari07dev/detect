from collections import defaultdict


class SimpleTracker:

    def __init__(self):
        self.track_history = defaultdict(list)

    def update(self, detections):

        tracked_objects = []

        for idx, detection in enumerate(detections):

            bbox = detection['bbox']

            tracked_objects.append({
                'track_id': idx,
                'bbox': bbox,
                'label': detection['label']
            })

            self.track_history[idx].append(bbox)

        return tracked_objects