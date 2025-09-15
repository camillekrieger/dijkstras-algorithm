class HeapPQ:
    def __init__(self):
        self.Q = []
        self.positions = {}

    def insert(self, node):
        self.Q.append(node)

    def makequeue(self, keys, dist):
        for k in keys:
            self.insert((k, dist[k]))
        self.positions = {k: i for i, k in enumerate(keys)}

    def deletemin(self):
        min_value = self.Q[0]
        last_node = self.Q.pop()
        if self.Q:
            self.Q[0] = last_node
            self.positions[last_node[0]] = 0
            self.bubble_down(0)
        del self.positions[min_value[0]]
        return min_value[0]

    def decreasekey(self, node, new_min):
        i = self.positions.get(node)
        if i is None:
            return
        self.Q[i] = (node, new_min)
        self.bubble_up(i)


    def bubble_up(self, child_index):
        while child_index > 0:
            parent_index = (child_index - 1) // 2
            if self.Q[child_index][1] < self.Q[parent_index][1]:
                self.Q[parent_index], self.Q[child_index] = self.Q[child_index], self.Q[parent_index]
                self.positions[self.Q[child_index][0]] = child_index
                self.positions[self.Q[parent_index][0]] = parent_index
                child_index = parent_index
            else:
                break

    def bubble_down(self, parent_curr):
        while True:
            child_left = 2 * parent_curr + 1
            child_right = 2 * parent_curr + 2
            to_switch = parent_curr
            if child_left < len(self.Q) and self.Q[to_switch][1] > self.Q[child_left][1]:
                to_switch = child_left
            if child_right < len(self.Q) and self.Q[to_switch][1] > self.Q[child_right][1]:
                to_switch = child_right
            if to_switch == parent_curr:
                break
            self.Q[parent_curr], self.Q[to_switch] = self.Q[to_switch], self.Q[parent_curr]
            self.positions[self.Q[parent_curr][0]] = parent_curr
            self.positions[self.Q[to_switch][0]] = to_switch
            parent_curr = to_switch

class ArrayPQ:
    def __init__(self):
        self.Q = {}

    def insert(self, key, value):
        self.Q[key] = value

    def makequeue(self, keys, dist):
        for k in keys:
            self.insert(k, dist[k])

    def deletemin(self):
        min_value = min(self.Q, key=self.Q.get)
        self.Q.pop(min_value)
        return min_value

    def decreasekey(self, node, new_min):
        self.Q[node] = new_min