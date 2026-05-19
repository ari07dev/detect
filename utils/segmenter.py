class TemporalSegmenter:

    def __init__(self):

        self.current_action = None
        self.start_time = 0

        self.segments = []

    def update(self, timestamp, action):

        if self.current_action is None:
            self.current_action = action
            self.start_time = timestamp
            return

        if action != self.current_action:

            self.segments.append({
                'start_time': self.start_time,
                'end_time': timestamp,
                'action': self.current_action
            })

            self.current_action = action
            self.start_time = timestamp

    def finalize(self, end_time):

        self.segments.append({
            'start_time': self.start_time,
            'end_time': end_time,
            'action': self.current_action
        })

        return self.segments