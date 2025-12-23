class QueueVisualizer:
    def __init__(self, capacity=5):
        self.queue = []
        self.capacity = capacity
        self.counter = 0

    def _get_next_val(self):
        """Internal helper to generate dummy data"""
        val = (self.counter % 5) + 1
        self.counter += 1
        return val

    def enqueue(self):
        if len(self.queue) >= self.capacity:
            return "Error: Queue Full"
        item = self._get_next_val()
        self.queue.append(item)
        return f"Enqueued: {item}"

    def dequeue(self):
        if self.is_empty():
            return "Error: Queue Empty"
        return f"Dequeued: {self.queue.pop(0)}"

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        visual = " -> ".join(map(str, self.queue))
        print(f"\n[FRONT] {visual} [REAR]")