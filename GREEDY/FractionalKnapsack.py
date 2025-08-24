# Fractional Knapsack Problem

class Node:
    def __init__(self, weight, value):
        self.weight = weight
        self.value = value
        self.ratio = value / weight

    def __str__(self):
        return str(self.weight) + " " + str(self.value)

    def __lt__(self, other):
        return self.ratio > other.ratio
    
    def __gt__(self, other):
        return self.ratio < other.ratio
    
class FractionalKnapsack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def sort_items(self):
        self.items.sort()

    def solve(self):
        self.sort_items()
        total_value = 0
        for item in self.items:
            if item.weight <= self.capacity:
                self.capacity -= item.weight
                total_value += item.value
            else:
                fraction = self.capacity / item.weight
                total_value += item.value * fraction
                break
        return total_value
    
    