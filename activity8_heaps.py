"""
Activity 8 - Heaps and Priority Queues
Six hands-on activities with test cases.

Run:
    python activity8_heaps.py

No built-in heap library is used. MinHeap and MaxHeap are implemented
from scratch using Python lists.
"""


# ============================================================
# ACTIVITY 1: MIN-HEAP
# ============================================================

class MinHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def peek(self):
        if not self.heap:
            return None
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        index = len(self.heap) - 1

        # Move the new value upward while it is smaller than its parent.
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def extract(self):
        if not self.heap:
            return None

        smallest = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            index = 0

            # Move the root downward until the min-heap property is restored.
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smallest_index = index

                if (left < len(self.heap) and
                        self.heap[left] < self.heap[smallest_index]):
                    smallest_index = left

                if (right < len(self.heap) and
                        self.heap[right] < self.heap[smallest_index]):
                    smallest_index = right

                if smallest_index == index:
                    break

                self.heap[index], self.heap[smallest_index] = (
                    self.heap[smallest_index], self.heap[index]
                )
                index = smallest_index

        return smallest


def test_min_heap():
    print("\nACTIVITY 1: MIN-HEAP")

    heap = MinHeap()
    print("Empty extract:", heap.extract())
    print("Empty peek:", heap.peek())
    print("Empty size:", heap.size())

    heap.insert(10)
    print("Single element peek:", heap.peek())
    print("Single element extract:", heap.extract())

    values = [5, 9, 11, 14, 19, 17, 18, 13]
    for value in values:
        heap.insert(value)

    print("Original input:", values)
    print("Peek:", heap.peek())
    print("Size:", heap.size())

    extracted = []
    while heap.size() > 0:
        extracted.append(heap.extract())

    print("Extracted in ascending order:", extracted)
    print("Matches required output:", extracted == [5, 9, 11, 13, 14, 17, 18, 19])

    duplicate_heap = MinHeap()
    for value in [4, 2, 4, 2, 4]:
        duplicate_heap.insert(value)

    duplicates = []
    while duplicate_heap.size() > 0:
        duplicates.append(duplicate_heap.extract())

    print("Duplicate test:", duplicates)


# ============================================================
# ACTIVITY 2: MAX-HEAP
# ============================================================

class MaxHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def peek(self):
        if not self.heap:
            return None
        return self.heap[0]

    def insert(self, value):
        self.heap.append(value)
        index = len(self.heap) - 1

        # Move the new value upward while it is larger than its parent.
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] > self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def extract(self):
        if not self.heap:
            return None

        largest = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            index = 0

            # Move the root downward until the max-heap property is restored.
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                largest_index = index

                if (left < len(self.heap) and
                        self.heap[left] > self.heap[largest_index]):
                    largest_index = left

                if (right < len(self.heap) and
                        self.heap[right] > self.heap[largest_index]):
                    largest_index = right

                if largest_index == index:
                    break

                self.heap[index], self.heap[largest_index] = (
                    self.heap[largest_index], self.heap[index]
                )
                index = largest_index

        return largest


def test_max_heap():
    print("\nACTIVITY 2: MAX-HEAP")

    heap = MaxHeap()
    print("Empty extract:", heap.extract())
    print("Empty peek:", heap.peek())
    print("Empty size:", heap.size())

    heap.insert(10)
    print("Single element peek:", heap.peek())
    print("Single element extract:", heap.extract())

    values = [5, 9, 11, 14, 19, 17, 18, 13]
    for value in values:
        heap.insert(value)

    print("Original input:", values)
    print("Peek:", heap.peek())
    print("Size:", heap.size())

    extracted = []
    while heap.size() > 0:
        extracted.append(heap.extract())

    print("Extracted in descending order:", extracted)
    print("Matches required output:", extracted == [19, 18, 17, 14, 13, 11, 9, 5])

    duplicate_heap = MaxHeap()
    for value in [4, 2, 4, 2, 4]:
        duplicate_heap.insert(value)

    duplicates = []
    while duplicate_heap.size() > 0:
        duplicates.append(duplicate_heap.extract())

    print("Duplicate test:", duplicates)


# ============================================================
# ACTIVITY 3: HEAP SORT USING THE MAX-HEAP
# ============================================================

def heap_sort(numbers):
    max_heap = MaxHeap()

    for number in numbers:
        max_heap.insert(number)

    # Fill the result from right to left with the largest values.
    result = [0] * len(numbers)

    for index in range(len(numbers) - 1, -1, -1):
        result[index] = max_heap.extract()

    return result


def test_heap_sort():
    print("\nACTIVITY 3: HEAP SORT")

    test_cases = [
        [4, 10, 3, 5, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [4, 2, 4, 1, 2],
        [],
        [7],
        [8, 3, 12, 5, 1, 9, 3, 6, 10]
    ]

    for numbers in test_cases:
        result = heap_sort(numbers)
        print("Original:", numbers)
        print("Sorted:  ", result)
        print("Correct: ", result == sorted(numbers))
        print()


# ============================================================
# ACTIVITY 4: KTH LARGEST ELEMENT
# ============================================================

def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None

    min_heap = MinHeap()

    for number in numbers:
        min_heap.insert(number)

        # Keep only the k largest values in the min-heap.
        if min_heap.size() > k:
            min_heap.extract()

    # The smallest value among the k largest is the kth largest.
    return min_heap.peek()


def test_kth_largest():
    print("\nACTIVITY 4: KTH LARGEST")

    numbers = [3, 2, 1, 5, 6, 4]
    k = 2

    answer = kth_largest(numbers, k)
    sorted_answer = sorted(numbers, reverse=True)[k - 1]

    print("Numbers:", numbers)
    print("k:", k)
    print("Kth largest:", answer)
    print("Sorting verification:", sorted_answer)
    print("Matches sorting:", answer == sorted_answer)

    test_cases = [
        ([10], 1),
        ([5, 5, 3, 2, 5], 2),
        ([12, 4, 8, 20, 15, 3, 17], 3),
        ([], 1),
        ([1, 2, 3], 0),
        ([1, 2, 3], 4)
    ]

    for values, position in test_cases:
        result = kth_largest(values, position)
        print(f"Test {values}, k={position}: {result}")


# ============================================================
# ACTIVITY 5: MERGE K SORTED ARRAYS
# ============================================================

def merge_k_sorted_arrays(arrays):
    min_heap = MinHeap()

    # Each heap item contains (value, source array, position in that array).
    # The extra values identify where the next item should come from.
    for array_index, array in enumerate(arrays):
        if array:
            min_heap.insert((array[0], array_index, 0))

    result = []

    while min_heap.size() > 0:
        value, array_index, element_index = min_heap.extract()
        result.append(value)

        next_index = element_index + 1

        # Add the next value from the same source array, if one exists.
        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]
            min_heap.insert((next_value, array_index, next_index))

    return result


def test_merge_k_sorted_arrays():
    print("\nACTIVITY 5: MERGE K SORTED ARRAYS")

    test_cases = [
        [[1, 4, 7], [2, 5, 8, 10], [3, 6, 9]],
        [[], [], []],
        [[5]],
        [[1, 2, 2], [2, 3, 3], [1, 4]],
        [[1, 5, 9, 13], [2, 6, 10], [3, 7, 11, 15], [4, 8, 12]]
    ]

    for arrays in test_cases:
        merged = merge_k_sorted_arrays(arrays)
        is_sorted = all(
            merged[index] <= merged[index + 1]
            for index in range(len(merged) - 1)
        )

        print("Original arrays:", arrays)
        print("Merged array:", merged)
        print("Fully sorted:", is_sorted)
        print()


# ============================================================
# ACTIVITY 6: PRIORITY SCHEDULER (STRETCH)
# ============================================================

def priority_scheduler(jobs):
    priority_queue = MaxHeap()

    # Each job is (name, priority).
    # Store (priority, negative arrival order, job name).
    # This makes higher priorities come first. For equal priorities,
    # the job that arrived earlier comes first.
    for order, job in enumerate(jobs):
        name, priority = job
        priority_queue.insert((priority, -order, name))

    release_order = []

    while priority_queue.size() > 0:
        priority, negative_order, name = priority_queue.extract()
        release_order.append(name)

    return release_order


def test_priority_scheduler():
    print("\nACTIVITY 6: PRIORITY SCHEDULER")

    jobs = [
        ("Job A", 2),
        ("Job B", 5),
        ("Job C", 1),
        ("Job D", 4),
        ("Job E", 3)
    ]

    print("Original jobs:", jobs)
    print("Release order:", priority_scheduler(jobs))

    print("Empty jobs:", priority_scheduler([]))
    print("Single job:", priority_scheduler([("Job A", 5)]))

    duplicate_jobs = [
        ("Job A", 3),
        ("Job B", 3),
        ("Job C", 5),
        ("Job D", 5)
    ]
    print("Duplicate priorities:", priority_scheduler(duplicate_jobs))

    longer_jobs = [
        ("Job A", 2),
        ("Job B", 8),
        ("Job C", 4),
        ("Job D", 10),
        ("Job E", 1),
        ("Job F", 7),
        ("Job G", 5)
    ]
    print("Long sequence:", priority_scheduler(longer_jobs))


# ============================================================
# MAIN PROGRAM: RUN ALL SIX ACTIVITIES
# ============================================================

if __name__ == "__main__":
    test_min_heap()
    test_max_heap()
    test_heap_sort()
    test_kth_largest()
    test_merge_k_sorted_arrays()
    test_priority_scheduler()

    print("\nAll Activity 8 tests have finished.")
