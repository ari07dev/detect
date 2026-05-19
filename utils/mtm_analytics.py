class MTMAnalytics:

    def generate(self, segments):

        analytics = {
            'walking_time': 0,
            'grasp_count': 0,
            'tool_usage_time': 0,
            'idle_time': 0
        }

        for segment in segments:

            duration = (
                segment['end_time'] -
                segment['start_time']
            )

            action = segment['action']

            if action == 'walking':
                analytics['walking_time'] += duration

            elif action == 'grasp':
                analytics['grasp_count'] += 1

            elif action == 'tightening':
                analytics['tool_usage_time'] += duration

            elif action == 'standing':
                analytics['idle_time'] += duration

        return analytics