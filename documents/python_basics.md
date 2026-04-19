# Python Basics

## What is Python?

Python is a high-level, interpreted programming language known for its clean syntax and readability. Created by Guido van Rossum and first released in 1991, Python has become one of the most popular languages in the world, especially in data science, machine learning, web development, and automation.

Python uses indentation to define code blocks rather than curly braces, which enforces readable code structure. It supports multiple programming paradigms including procedural, object-oriented, and functional programming.

## Data Types

Python has several built-in data types that form the foundation of every program:

**Integers** (`int`) represent whole numbers like `42`, `-7`, or `1000`. They have arbitrary precision, meaning they can be as large as your memory allows.

**Floats** (`float`) represent decimal numbers like `3.14` or `-0.001`. They use IEEE 754 double-precision format, which means they have limited precision for very large or very small numbers.

**Strings** (`str`) represent text, enclosed in single or double quotes: `"hello"` or `'world'`. Strings are immutable — once created, they cannot be changed. Operations like concatenation create new strings.

**Booleans** (`bool`) represent `True` or `False`. They are used in conditions and logical operations. In Python, `bool` is a subclass of `int`, where `True` equals `1` and `False` equals `0`.

**Lists** (`list`) are ordered, mutable collections: `[1, 2, 3]`. Lists can contain mixed types and support indexing, slicing, and methods like `append()`, `pop()`, and `sort()`.

**Dictionaries** (`dict`) are key-value mappings: `{"name": "Alice", "age": 30}`. Keys must be immutable (strings, numbers, tuples), and lookup by key is extremely fast due to hash-based implementation.

## Variables and Assignment

Variables in Python are created by assignment. There is no need to declare a type — Python infers it automatically:

```python
name = "Alice"       # str
age = 30             # int
height = 1.75        # float
is_student = True    # bool
```

Python uses dynamic typing, meaning a variable can be reassigned to a different type at any time. This flexibility is convenient but requires discipline to avoid type-related bugs in large codebases.

## Control Flow

### If Statements

Conditional execution uses `if`, `elif`, and `else`:

```python
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
```

Python evaluates conditions top-down and executes only the first matching block.

### For Loops

For loops iterate over sequences like lists, strings, or ranges:

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

The `range()` function generates number sequences: `range(5)` produces `0, 1, 2, 3, 4`. This is commonly used for counting loops:

```python
for i in range(10):
    print(i)
```

### While Loops

While loops repeat as long as a condition is true:

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

Be careful with while loops — forgetting to update the condition variable creates an infinite loop.

## Functions

Functions encapsulate reusable logic. They are defined with the `def` keyword:

```python
def greet(name):
    return f"Hello, {name}!"
```

Functions can have default parameters, making some arguments optional:

```python
def power(base, exponent=2):
    return base ** exponent
```

Python functions are first-class objects — they can be assigned to variables, passed as arguments, and returned from other functions. This enables powerful patterns like callbacks and decorators.

## Lists and List Comprehensions

Lists are the most commonly used data structure in Python. List comprehensions provide a concise way to create new lists by transforming or filtering existing ones:

```python
squares = [x ** 2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
```

This is more readable and faster than building lists with loops and `append()`.

## Error Handling

Python uses `try/except` blocks to handle errors gracefully:

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

You can catch specific exception types, handle them differently, and use `finally` for cleanup code that runs regardless of whether an error occurred.

## Modules and Imports

Python's module system lets you organize code into separate files and reuse code from the standard library or third-party packages:

```python
import math
from datetime import datetime
from collections import Counter
```

The `pip` package manager installs third-party packages from PyPI, Python's package repository. A `requirements.txt` file lists project dependencies for reproducible environments.
