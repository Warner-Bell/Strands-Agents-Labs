# 🐍 Python Basics Reference

> **A quick reference guide for Python concepts used in this Strands Agents training repository**

This guide covers the Python syntax, methods, and patterns you'll encounter throughout the labs and templates. Perfect for developers new to Python or those needing a refresher.

---

## 📋 Table of Contents

- [Basic Syntax](#basic-syntax)
- [Variables and Data Types](#variables-and-data-types)
- [String Operations](#string-operations)
- [Lists and Dictionaries](#lists-and-dictionaries)
- [Functions](#functions)
- [Classes](#classes)
- [Control Flow](#control-flow)
- [Error Handling](#error-handling)
- [Imports and Modules](#imports-and-modules)
- [Decorators](#decorators)
- [Type Hints](#type-hints)
- [F-Strings and Formatting](#f-strings-and-formatting)
- [File Operations](#file-operations)
- [Common Patterns in This Repo](#common-patterns-in-this-repo)

---

## Basic Syntax

### Comments
```python
# Single line comment

"""
Multi-line comment
or docstring
"""

# Inline comment
x = 5  # This assigns 5 to x
```

### Shebang Line
```python
#!/usr/bin/env python3
# This line tells Unix systems to run this file with Python 3
# Must be the FIRST line of the file
```

### Entry Point Guard
```python
if __name__ == "__main__":
    main()
```
**What it does:** Only runs `main()` when the script is executed directly, not when imported as a module.

**Why we use it:** Allows the file to be both a runnable script AND an importable module.

---

## Variables and Data Types

### Basic Types
```python
# Strings
name = "Strands Agent"
message = 'Hello World'
multi_line = """This is a
multi-line string"""

# Numbers
count = 42              # Integer
temperature = 98.6      # Float
big_number = 1_000_000  # Underscores for readability

# Booleans
is_active = True
is_empty = False

# None (null equivalent)
result = None
```

### Type Checking
```python
# Check type
type(name)        # <class 'str'>
type(count)       # <class 'int'>

# Check if specific type
isinstance(name, str)     # True
isinstance(count, int)    # True
```

---

## String Operations

### Common String Methods
```python
text = "  Hello World  "

# Whitespace removal
text.strip()          # "Hello World" - removes leading/trailing whitespace
text.lstrip()         # "Hello World  " - removes leading whitespace
text.rstrip()         # "  Hello World" - removes trailing whitespace

# Case conversion
text.lower()          # "  hello world  "
text.upper()          # "  HELLO WORLD  "
text.title()          # "  Hello World  "

# Searching
text.find("World")    # 8 (index where found, -1 if not found)
"World" in text       # True

# Replacing
text.replace("World", "Python")  # "  Hello Python  "

# Splitting and joining
"a,b,c".split(",")    # ['a', 'b', 'c']
",".join(['a', 'b'])  # "a,b"

# Checking content
text.startswith("  H")  # True
text.endswith("  ")     # True
text.isdigit()          # False
text.isalpha()          # False (has spaces)
```

### Used in Labs
```python
# Getting user input and cleaning it
user_input = input("You: ").strip()

# Checking for exit commands
if user_input.lower() in ['quit', 'exit']:
    break
```

---

## Lists and Dictionaries

### Lists
```python
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True]
empty = []

# Accessing elements
fruits[0]         # "apple" (first element)
fruits[-1]        # "cherry" (last element)
fruits[1:3]       # ["banana", "cherry"] (slicing)

# Modifying lists
fruits.append("date")      # Add to end
fruits.insert(0, "apricot") # Insert at index
fruits.remove("banana")    # Remove by value
fruits.pop()               # Remove and return last item
fruits.pop(0)              # Remove and return item at index

# List operations
len(fruits)               # Number of items
"apple" in fruits         # True if exists
fruits.sort()             # Sort in place
sorted(fruits)            # Return sorted copy

# Iterating
for fruit in fruits:
    print(fruit)

# With index
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Starting enumerate at 1
for i, fruit in enumerate(fruits, 1):
    print(f"{i}: {fruit}")  # 1: apple, 2: banana, etc.
```

### Dictionaries
```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 30,
    "city": "Seattle"
}

# Accessing values
person["name"]            # "Alice"
person.get("name")        # "Alice"
person.get("job", "N/A")  # "N/A" (default if key missing)

# Modifying
person["age"] = 31        # Update value
person["job"] = "Engineer" # Add new key

# Checking keys
"name" in person          # True
person.keys()             # dict_keys(['name', 'age', 'city'])
person.values()           # dict_values(['Alice', 30, 'Seattle'])
person.items()            # dict_items([('name', 'Alice'), ...])

# Iterating
for key in person:
    print(f"{key}: {person[key]}")

for key, value in person.items():
    print(f"{key}: {value}")
```

### Used in Labs
```python
# Test scenarios as list of dictionaries
test_scenarios = [
    {"name": "Scenario 1", "query": "What is AI?"},
    {"name": "Scenario 2", "query": "Explain ML"},
]

for scenario in test_scenarios:
    print(scenario["name"])
    agent(scenario["query"])
```

---

## Functions

### Basic Functions
```python
# Simple function
def greet():
    print("Hello!")

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

# Function with return value
def add(a, b):
    return a + b

# Function with default parameters
def greet_with_message(name, message="Hello"):
    return f"{message}, {name}!"

# Function with keyword arguments
def create_agent(name, model="default", temperature=0.7):
    return f"Agent: {name}, Model: {model}, Temp: {temperature}"

# Calling with keyword arguments
create_agent("MyAgent", temperature=0.5, model="claude")
```

### **kwargs (Keyword Arguments)
```python
# **kwargs collects all keyword arguments into a dictionary
def callback(**kwargs):
    data = kwargs.get("data", "")
    event = kwargs.get("event_type", "unknown")
    print(f"Data: {data}, Event: {event}")

# Calling
callback(data="Hello", event_type="message", extra="ignored")
# Output: Data: Hello, Event: unknown
```

### Used in Labs - Callback Pattern
```python
def colored_callback(**kwargs):
    data = kwargs.get("data", "")  # Get "data" key, default to empty string
    if data:
        print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)

agent = Agent(callback_handler=colored_callback)
```

---

## Classes

### Basic Class Structure
```python
class Colors:
    # Class attributes (shared by all instances)
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    RESET = '\033[0m'

# Using class attributes
print(f"{Colors.GREEN}Hello{Colors.RESET}")
```

### Class with Methods
```python
class AgentMetrics:
    def __init__(self):
        # Instance attributes (unique to each instance)
        self.total_requests = 0
        self.errors = 0
    
    def record_request(self):
        self.total_requests += 1
    
    def record_error(self):
        self.errors += 1
    
    def get_summary(self):
        return {
            "requests": self.total_requests,
            "errors": self.errors
        }

# Using the class
metrics = AgentMetrics()
metrics.record_request()
metrics.record_request()
print(metrics.get_summary())  # {'requests': 2, 'errors': 0}
```

### Used in Labs
```python
class SecureAgentManager:
    def __init__(self):
        self.load_secure_config()
        self.validate_environment()
    
    def load_secure_config(self):
        load_dotenv()
    
    def create_secure_agent(self, system_prompt=None):
        return Agent(system_prompt=system_prompt)
```

---

## Control Flow

### If/Elif/Else
```python
temperature = 75

if temperature > 80:
    print("Hot")
elif temperature > 60:
    print("Pleasant")
else:
    print("Cold")

# Ternary operator (one-line if)
status = "Hot" if temperature > 80 else "Not hot"
```

### Loops
```python
# For loop with range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

# While loop
count = 0
while count < 5:
    print(count)
    count += 1

# Infinite loop with break
while True:
    user_input = input("Enter command: ")
    if user_input == "quit":
        break  # Exit the loop
    if not user_input:
        continue  # Skip to next iteration
    print(f"You entered: {user_input}")
```

### Used in Labs - Interactive Loop
```python
while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() in ['quit', 'exit']:
        break
    
    if not user_input:
        continue
    
    response = agent(user_input)
    print(f"Agent: {response}")
```

---

## Error Handling

### Try/Except
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Multiple exception types
try:
    value = int("not a number")
except ValueError:
    print("Invalid number format")
except TypeError:
    print("Type error occurred")

# Catch any exception
try:
    risky_operation()
except Exception as e:
    print(f"Error: {e}")

# With finally (always runs)
try:
    file = open("data.txt")
    data = file.read()
except FileNotFoundError:
    print("File not found")
finally:
    file.close()  # Always executes
```

### Used in Labs
```python
try:
    agent = Agent(callback_handler=colored_callback)
    print("✅ Agent ready!")
except Exception as e:
    print(f"❌ Error creating agent: {e}")
    print("💡 Make sure AWS credentials are configured")
    return

# Nested try/except for interactive mode
try:
    while True:
        try:
            response = agent(user_input)
            print(response)
        except Exception as e:
            print(f"Error: {e}")
except KeyboardInterrupt:
    print("\n👋 Goodbye!")
```

### KeyboardInterrupt
```python
# Catches Ctrl+C
try:
    while True:
        user_input = input("You: ")
        # ... process input
except KeyboardInterrupt:
    print("\n\n👋 Goodbye!")
```

---

## Imports and Modules

### Import Styles
```python
# Import entire module
import os
os.getenv("API_KEY")

# Import specific items
from strands import Agent
agent = Agent()

# Import with alias
import numpy as np
from strands.models import BedrockModel as BM

# Import multiple items
from strands import Agent, tool
from typing import Optional, Dict, List
```

### Common Imports in Labs
```python
# Core Strands
from strands import Agent
from strands import Agent, tool  # When creating custom tools

# Model providers
from strands.models import BedrockModel
from strands.models.anthropic import AnthropicModel
from strands.models.litellm import LiteLLMModel
from strands.models.ollama import OllamaModel

# Tools
from strands_tools import http_request, use_aws

# Environment
from dotenv import load_dotenv
import os

# Standard library
import sys
import time
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List, Any
```

---

## Decorators

### What is a Decorator?
A decorator is a function that modifies another function's behavior.

```python
# Basic decorator syntax
@decorator_name
def my_function():
    pass

# This is equivalent to:
def my_function():
    pass
my_function = decorator_name(my_function)
```

### The @tool Decorator
```python
from strands import tool

@tool
def fahrenheit_to_celsius(fahrenheit: float) -> dict:
    """
    Convert temperature from Fahrenheit to Celsius.
    
    Args:
        fahrenheit: Temperature in Fahrenheit degrees
        
    Returns:
        Dictionary with conversion result
    """
    celsius = (fahrenheit - 32) * 5/9
    return {"celsius": round(celsius, 2)}

# The @tool decorator:
# 1. Registers the function as an agent-callable tool
# 2. Uses the docstring to tell the agent what the tool does
# 3. Uses type hints to understand parameter types
```

### Custom Decorator Example
```python
from functools import wraps

def retry_with_backoff(max_retries=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    time.sleep(2 ** attempt)
        return wrapper
    return decorator

@retry_with_backoff(max_retries=3)
def call_api():
    # This will retry up to 3 times with exponential backoff
    pass
```

---

## Type Hints

### Basic Type Hints
```python
# Variable annotations
name: str = "Alice"
age: int = 30
temperature: float = 98.6
is_active: bool = True

# Function type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"

def add(a: int, b: int) -> int:
    return a + b

# Optional (can be None)
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    # Returns str or None
    return None

# Collections
from typing import List, Dict, Tuple, Any

def process_items(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

# Multiple types
from typing import Union

def process(value: Union[str, int]) -> str:
    return str(value)
```

### Used in Labs
```python
@tool
def fahrenheit_to_celsius(fahrenheit: float) -> dict:
    """Convert F to C."""
    celsius = (fahrenheit - 32) * 5/9
    return {"celsius": round(celsius, 2)}

# The agent uses these type hints to:
# 1. Know what type of value to pass (float)
# 2. Understand what the tool returns (dict)
```

---

## F-Strings and Formatting

### F-String Basics
```python
name = "Alice"
age = 30

# Basic f-string
print(f"Hello, {name}!")  # Hello, Alice!

# Expressions in f-strings
print(f"Next year: {age + 1}")  # Next year: 31

# Method calls
print(f"Upper: {name.upper()}")  # Upper: ALICE

# Formatting numbers
pi = 3.14159
print(f"Pi: {pi:.2f}")  # Pi: 3.14 (2 decimal places)

price = 1234.5
print(f"Price: ${price:,.2f}")  # Price: $1,234.50

# Padding and alignment
print(f"{name:>10}")  # "     Alice" (right-align, 10 chars)
print(f"{name:<10}")  # "Alice     " (left-align, 10 chars)
print(f"{name:^10}")  # "  Alice   " (center, 10 chars)
```

### ANSI Color Codes
```python
class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# Using colors in f-strings
print(f"{Colors.GREEN}Success!{Colors.RESET}")
print(f"{Colors.RED}Error!{Colors.RESET}")
print(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}")
```

### Print Options
```python
# end parameter (default is newline)
print("Hello", end="")      # No newline
print("World")              # Prints on same line

# flush parameter (immediate output)
print("Processing...", end="", flush=True)  # Shows immediately

# Used for streaming output
def colored_callback(**kwargs):
    data = kwargs.get("data", "")
    if data:
        print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
```

---

## File Operations

### Reading Files
```python
# Basic file reading
with open("file.txt", "r") as f:
    content = f.read()

# Read lines
with open("file.txt", "r") as f:
    lines = f.readlines()  # List of lines

# Read line by line
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())
```

### Writing Files
```python
# Write (overwrites)
with open("file.txt", "w") as f:
    f.write("Hello World")

# Append
with open("file.txt", "a") as f:
    f.write("\nNew line")
```

### Path Operations
```python
from pathlib import Path

# Create path object
path = Path("data/file.txt")

# Check existence
path.exists()       # True/False
path.is_file()      # True if file
path.is_dir()       # True if directory

# Get parts
path.name           # "file.txt"
path.stem           # "file"
path.suffix         # ".txt"
path.parent         # Path("data")

# Create directories
path.parent.mkdir(parents=True, exist_ok=True)

# Resolve to absolute path
path.resolve()      # Full absolute path
```

---

## Common Patterns in This Repo

### Environment Variables
```python
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get environment variable
api_key = os.getenv("API_KEY")
api_key = os.getenv("API_KEY", "default_value")  # With default

# Check if set
if not os.getenv("API_KEY"):
    print("API_KEY not configured!")
```

### Agent Creation Pattern
```python
from strands import Agent
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    # Define callback for colored output
    def colored_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    # Create agent
    agent = Agent(
        system_prompt="You are a helpful assistant.",
        callback_handler=colored_callback
    )
    
    # Use agent
    response = agent("Hello!")

if __name__ == "__main__":
    main()
```

### Interactive Loop Pattern
```python
def main():
    agent = Agent(callback_handler=colored_callback)
    
    print("Type 'quit' to exit\n")
    
    try:
        while True:
            user_input = input(f"{Colors.CYAN}You: {Colors.RESET}").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if not user_input:
                continue
            
            try:
                print(f"{Colors.GREEN}Agent: ", end="", flush=True)
                agent(user_input)
                print(f"{Colors.RESET}\n")
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.RESET}")
                
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
```

### Custom Tool Pattern
```python
from strands import Agent, tool

@tool
def my_tool(param1: str, param2: int = 10) -> dict:
    """
    Brief description of what this tool does.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter (default: 10)
        
    Returns:
        Dictionary with results
    """
    result = f"{param1} processed {param2} times"
    return {
        "result": result,
        "param1": param1,
        "param2": param2
    }

# Use with agent
agent = Agent(tools=[my_tool])
```

---

## Quick Reference Card

| Concept | Syntax | Example |
|---------|--------|---------|
| **F-string** | `f"text {var}"` | `f"Hello, {name}!"` |
| **List comprehension** | `[x for x in items]` | `[x*2 for x in [1,2,3]]` |
| **Dict comprehension** | `{k:v for k,v in items}` | `{k:len(k) for k in words}` |
| **Ternary** | `a if condition else b` | `"yes" if x > 0 else "no"` |
| **Unpack dict** | `**kwargs` | `func(**{"a": 1, "b": 2})` |
| **Unpack list** | `*args` | `func(*[1, 2, 3])` |
| **Lambda** | `lambda x: x*2` | `sorted(items, key=lambda x: x.name)` |
| **Walrus** | `:=` | `if (n := len(a)) > 10:` |

---

## Additional Resources

- [Official Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Cheat Sheet](https://www.pythoncheatsheet.org/)
- [Real Python Tutorials](https://realpython.com/)
- [Strands Agents Documentation](https://strandsagents.com)

---

**Last Updated:** 2025-11-29  
**Version:** 1.0.0
