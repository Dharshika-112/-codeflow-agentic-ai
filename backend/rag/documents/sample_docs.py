"""
Knowledge base for RAG — programming concepts, patterns, best practices.
These are embedded into FAISS on startup and retrieved per-query to enrich Gemini explanations.
"""

DOCUMENTS = [
    # ── Functions ──
    {"id": "functions_basics", "text": "A function is a reusable block of code that performs a specific task. Functions improve code modularity, reusability, and readability. They accept parameters as input and return a result."},
    {"id": "functions_parameters", "text": "Function parameters allow passing data into a function. Parameters make functions flexible and reusable across different inputs. Default parameters provide fallback values when arguments are not supplied."},
    {"id": "functions_return", "text": "The return statement sends a value back to the caller. A function without a return statement returns None in Python. Functions should have a single clear responsibility."},
    {"id": "pure_functions", "text": "A pure function always returns the same output for the same input and has no side effects. Pure functions are easier to test, debug, and reason about."},
    {"id": "recursion_basics", "text": "Recursion is when a function calls itself to solve a smaller version of the same problem. Every recursive function must have a base case to stop the recursion and prevent stack overflow."},
    {"id": "recursion_stack", "text": "Each recursive call adds a new frame to the call stack. Deep recursion can cause a stack overflow error. Tail recursion and memoization can optimize recursive solutions."},

    # ── Loops ──
    {"id": "for_loop", "text": "A for loop iterates over a sequence such as a list, range, or string. It is used when the number of iterations is known in advance. For loops are ideal for processing collections element by element."},
    {"id": "while_loop", "text": "A while loop repeats as long as a condition is true. It is used when the number of iterations is not known in advance. Always ensure the loop condition eventually becomes false to avoid infinite loops."},
    {"id": "nested_loops", "text": "Nested loops are loops inside other loops. They are commonly used for 2D data structures like matrices. Nested loops have O(n²) time complexity which can be slow for large inputs."},
    {"id": "loop_optimization", "text": "Move invariant calculations outside the loop body to improve performance. Use break to exit early when the result is found. List comprehensions are faster and more Pythonic than equivalent for loops."},

    # ── Data Structures ──
    {"id": "arrays_lists", "text": "Arrays and lists store ordered collections of elements. Accessing an element by index is O(1). Inserting or deleting at the beginning is O(n) because elements must shift."},
    {"id": "linked_list", "text": "A linked list stores elements as nodes where each node points to the next. Insertion and deletion at the head is O(1). Searching requires O(n) traversal from the head."},
    {"id": "stack", "text": "A stack follows Last In First Out (LIFO) order. Push adds to the top, pop removes from the top. Stacks are used in function call management, undo operations, and expression evaluation."},
    {"id": "queue", "text": "A queue follows First In First Out (FIFO) order. Enqueue adds to the back, dequeue removes from the front. Queues are used in scheduling, BFS traversal, and task management."},
    {"id": "hash_map", "text": "A hash map stores key-value pairs with O(1) average lookup, insert, and delete. Hash collisions can degrade performance to O(n) in the worst case. Python dictionaries are implemented as hash maps."},
    {"id": "binary_tree", "text": "A binary tree is a hierarchical structure where each node has at most two children. Binary search trees maintain sorted order for O(log n) search. Tree traversal can be inorder, preorder, or postorder."},

    # ── Algorithms ──
    {"id": "binary_search", "text": "Binary search finds a target in a sorted array by repeatedly halving the search space. It has O(log n) time complexity. Binary search requires the array to be sorted before searching."},
    {"id": "bubble_sort", "text": "Bubble sort repeatedly swaps adjacent elements that are out of order. It has O(n²) time complexity making it inefficient for large datasets. It is simple to implement and useful for educational purposes."},
    {"id": "merge_sort", "text": "Merge sort divides the array in half, recursively sorts each half, then merges them. It has O(n log n) time complexity and O(n) space complexity. It is a stable sorting algorithm."},
    {"id": "quick_sort", "text": "Quick sort selects a pivot and partitions elements around it. Average case is O(n log n) but worst case is O(n²) with a bad pivot. In-place sorting makes it memory efficient."},
    {"id": "linear_search", "text": "Linear search checks each element one by one until the target is found. It has O(n) time complexity. It works on unsorted arrays unlike binary search."},

    # ── Complexity ──
    {"id": "complexity_o1", "text": "O(1) constant time complexity means the operation takes the same time regardless of input size. Examples include array index access and hash map lookup."},
    {"id": "complexity_on", "text": "O(n) linear time complexity means runtime grows proportionally with input size. Single loops over n elements are typically O(n)."},
    {"id": "complexity_on2", "text": "O(n²) quadratic time complexity occurs with nested loops over the same input. Bubble sort and selection sort are O(n²). Avoid for large datasets."},
    {"id": "complexity_ologn", "text": "O(log n) logarithmic complexity halves the problem size each step. Binary search and balanced BST operations are O(log n). Very efficient for large inputs."},
    {"id": "complexity_onlogn", "text": "O(n log n) is the optimal complexity for comparison-based sorting. Merge sort and heap sort achieve O(n log n). Better than O(n²) for large datasets."},
    {"id": "space_complexity", "text": "Space complexity measures how much memory an algorithm uses relative to input size. O(1) space means constant memory. Recursive algorithms often use O(n) stack space."},

    # ── OOP ──
    {"id": "classes_objects", "text": "A class is a blueprint for creating objects. Objects are instances of a class with their own state and behavior. Classes encapsulate data and methods that operate on that data."},
    {"id": "inheritance", "text": "Inheritance allows a class to inherit attributes and methods from a parent class. It promotes code reuse and establishes an is-a relationship. Python supports multiple inheritance."},
    {"id": "encapsulation", "text": "Encapsulation hides internal implementation details and exposes only necessary interfaces. Private attributes prevent direct external access. Getters and setters control access to class data."},
    {"id": "polymorphism", "text": "Polymorphism allows different classes to be treated as the same type through a common interface. Method overriding lets subclasses provide specific implementations. Duck typing in Python enables polymorphism without explicit interfaces."},

    # ── Best Practices ──
    {"id": "input_validation", "text": "Always validate function inputs before processing. Check for None, empty collections, negative numbers, and out-of-range values. Raise meaningful exceptions with clear error messages."},
    {"id": "type_hints", "text": "Type hints in Python improve code readability and enable static analysis tools. Use def add(a: int, b: int) -> int syntax. Type hints do not enforce types at runtime but serve as documentation."},
    {"id": "docstrings", "text": "Docstrings document what a function does, its parameters, and return value. Use triple quotes immediately after the function definition. Good documentation makes code maintainable and understandable."},
    {"id": "dry_principle", "text": "DRY stands for Don't Repeat Yourself. Extract repeated logic into reusable functions. Duplication makes code harder to maintain and introduces inconsistency bugs."},
    {"id": "single_responsibility", "text": "The Single Responsibility Principle states that a function or class should do one thing only. Small focused functions are easier to test, debug, and reuse."},
    {"id": "error_handling", "text": "Use try-except blocks to handle exceptions gracefully. Catch specific exceptions rather than bare except. Always clean up resources in finally blocks."},
]
