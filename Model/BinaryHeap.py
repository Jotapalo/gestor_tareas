class BinaryHeap:
    """Max-Heap priority queue based on task priority.
    Higher priority value = higher priority (alta > media > baja).
    """
    
    def __init__(self):
        self.heap = []  # Array of (priority_value, task_id, task) tuples
        self.priority_map = {"baja": 1, "media": 2, "alta": 3}
        self.task_indices = {}  # Maps task_id -> index in heap array
    
    def _parent(self, i):
        return (i - 1) // 2
    
    def _left_child(self, i):
        return 2 * i + 1
    
    def _right_child(self, i):
        return 2 * i + 2
    
    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.task_indices[self.heap[i][1]] = i
        self.task_indices[self.heap[j][1]] = j
    
    def _heapify_up(self, i):
        """Move element up to maintain max-heap property."""
        while i > 0:
            p = self._parent(i)
            if self.heap[i][0] > self.heap[p][0]:
                self._swap(i, p)
                i = p
            else:
                break
    
    def _heapify_down(self, i):
        """Move element down to maintain max-heap property."""
        n = len(self.heap)
        while self._left_child(i) < n:
            largest = i
            left = self._left_child(i)
            right = self._right_child(i)
            
            if self.heap[left][0] > self.heap[largest][0]:
                largest = left
            if right < n and self.heap[right][0] > self.heap[largest][0]:
                largest = right
            
            if largest != i:
                self._swap(i, largest)
                i = largest
            else:
                break
    
    def insert(self, task_id, priority, task_obj):
        """Insert a task into the heap. Returns True if successful."""
        priority_val = self.priority_map.get(priority, 1)
        self.heap.append((priority_val, task_id, task_obj))
        index = len(self.heap) - 1
        self.task_indices[task_id] = index
        self._heapify_up(index)
        return True
    
    def extract_max(self):
        """Remove and return the task with highest priority (max-heap)."""
        if not self.heap:
            return None
        
        max_task = self.heap[0]
        last = self.heap.pop()
        
        if self.heap:
            self.heap[0] = last
            self.task_indices[last[1]] = 0
            self._heapify_down(0)
        
        # Clean up task_indices if the removed task was tracked
        if max_task[1] in self.task_indices:
            del self.task_indices[max_task[1]]
        
        return max_task  # (priority_val, task_id, task_obj)
    
    def delete_by_id(self, task_id):
        """Delete a task from the heap by its task_id.
        Returns True if deleted, False if not found.
        """
        if task_id not in self.task_indices:
            return False
        
        index = self.task_indices[task_id]
        last = self.heap.pop()
        
        if index < len(self.heap):
            self.heap[index] = last
            self.task_indices[last[1]] = index
            # Re-heapify from this position
            self._heapify_up(index)
            self._heapify_down(index)
        
        # Clean up the task_id from indices
        if task_id in self.task_indices:
            del self.task_indices[task_id]
        
        return True
    
    def peek_max(self):
        """Return (but don't remove) the task with highest priority."""
        if not self.heap:
            return None
        return self.heap[0]
    
    def size(self):
        return len(self.heap)
    
    def is_empty(self):
        return len(self.heap) == 0
    
    def contains(self, task_id):
        """Check if a task_id is in the heap."""
        return task_id in self.task_indices

    def update_priority(self, task_id, new_priority):
        """Update the priority of an existing task and restore heap order."""
        if task_id not in self.task_indices:
            return False

        index = self.task_indices[task_id]
        _, _, task_obj = self.heap[index]
        new_val = self.priority_map.get(new_priority, 1)

        self.heap[index] = (new_val, task_id, task_obj)
        self._heapify_up(index)
        self._heapify_down(index)
        return True



