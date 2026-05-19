class MTMMapper:

    def __init__(self):

        self.mapping = {
            'walking': 'Walk',
            'standing': 'Stand',
            'reach': 'Reach',
            'grasp': 'Grasp',
            'place': 'Place',
            'tightening': 'Use Tool'
        }

    def map_action(self, action):

        return self.mapping.get(action, 'Unknown')