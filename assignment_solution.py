"""
==============================================================================
FILES, EXCEPTION HANDLING, LOGGING AND MEMORY MANAGEMENT - ASSIGNMENT
==============================================================================
This file contains:
    PART A : Answers to the 25 theory questions   (as comments/docstrings)
    PART B : Solutions to the 23 practical questions (as runnable code)

Run this file directly to execute all the practical demonstrations:
    python assignment_solution.py
==============================================================================
"""

import os
import logging
import sys

# Use a dedicated folder for all the sample files this script creates,
# so it doesn't clutter the directory it's run from.
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assignment_files")
os.makedirs(DATA_DIR, exist_ok=True)


def path(filename):
    """Helper to build a path inside the DATA_DIR folder."""
    return os.path.join(DATA_DIR, filename)


# ==============================================================================
# PART A: THEORY QUESTIONS AND ANSWERS
# ==============================================================================
"""
1. Difference between interpreted and compiled languages?
   - Compiled languages (C, C++) are translated entirely into machine code by
     a compiler before execution, producing a standalone executable.
   - Interpreted languages (Python) are executed line-by-line by an
     interpreter at runtime, without producing a separate machine-code file.
     This makes interpreted languages more portable but generally slower than
     compiled languages.

2. What is exception handling in Python?
   - It is a mechanism to detect and respond to runtime errors (exceptions)
     using try/except blocks, so the program doesn't crash abruptly and can
     handle the error gracefully.

3. Purpose of the finally block in exception handling?
   - The `finally` block always executes, whether an exception occurred or
     not. It's used for cleanup actions like closing files or releasing
     resources.

4. What is logging in Python?
   - Logging is the process of recording events/messages (info, warnings,
     errors) that occur while a program runs, using the built-in `logging`
     module, instead of using print statements.

5. Significance of the __del__ method in Python?
   - `__del__` is a destructor method, automatically called when an object is
     about to be destroyed (garbage collected). It's used to perform cleanup
     such as closing files or network connections.

6. Difference between `import` and `from ... import` in Python?
   - `import module` imports the whole module; you access members as
     `module.member`.
   - `from module import member` imports a specific member directly into the
     current namespace, so you can use it as `member` without the module
     prefix.

7. How can you handle multiple exceptions in Python?
   - By using multiple `except` blocks for different exception types, or by
     grouping exception types in a single except clause as a tuple:
     `except (TypeError, ValueError) as e:`

8. Purpose of the `with` statement when handling files in Python?
   - The `with` statement automatically manages resources by calling the
     object's context-manager protocol (`__enter__`/`__exit__`). For files,
     it guarantees the file is closed automatically, even if an exception
     occurs inside the block.

9. Difference between multithreading and multiprocessing?
   - Multithreading runs multiple threads within the same process, sharing
     memory; good for I/O-bound tasks but limited by Python's GIL for CPU-
     bound tasks.
   - Multiprocessing runs multiple separate processes, each with its own
     memory space and Python interpreter; better for CPU-bound tasks since it
     bypasses the GIL.

10. Advantages of using logging in a program?
    - Helps in debugging and monitoring, records the history of execution,
      provides different severity levels, can write to files/external
      systems, and is configurable without changing code (unlike print).

11. What is memory management in Python?
    - It's the process of allocating and freeing memory for objects
      automatically, handled by Python's private heap, reference counting,
      and the garbage collector.

12. Basic steps involved in exception handling in Python?
    - Wrap risky code in a `try` block.
    - Catch specific exceptions using one or more `except` blocks.
    - Optionally use `else` for code that runs if no exception occurs.
    - Optionally use `finally` for cleanup code that always runs.

13. Why is memory management important in Python?
    - Proper memory management prevents memory leaks, ensures efficient use
      of system resources, and keeps long-running programs stable and
      performant.

14. Role of try and except in exception handling?
    - `try` contains code that might raise an exception. `except` catches and
      handles a specific exception type if it's raised in the try block,
      preventing the program from crashing.

15. How does Python's garbage collection system work?
    - Python primarily uses reference counting: when an object's reference
      count drops to zero, it's deallocated immediately. Additionally, a
      cyclic garbage collector (the `gc` module) periodically detects and
      cleans up reference cycles that reference counting alone can't free.

16. Purpose of the else block in exception handling?
    - The `else` block in a try/except runs only if no exception was raised
      in the try block. It's useful for code that should run only on
      success.

17. Common logging levels in Python?
    - DEBUG, INFO, WARNING, ERROR, CRITICAL (in increasing order of
      severity).

18. Difference between os.fork() and multiprocessing in Python?
    - `os.fork()` is a low-level, Unix-only system call that creates a child
      process by duplicating the current one; you must manage everything
      manually.
    - The `multiprocessing` module is a high-level, cross-platform API built
      on top of OS primitives that provides process pools, queues, pipes,
      and easier inter-process communication.

19. Importance of closing a file in Python?
    - Closing a file releases the system resources associated with it,
      flushes any buffered writes to disk, and prevents data corruption or
      "too many open files" errors.

20. Difference between file.read() and file.readline()?
    - `read()` reads the entire file content (or a specified number of
      bytes/characters) at once as a single string.
    - `readline()` reads only one line at a time from the file.

21. What is the logging module in Python used for?
    - It's a built-in module used to emit log messages from Python programs
      at different severity levels, to different destinations (console,
      files, network), with configurable formatting.

22. What is the os module in Python used for in file handling?
    - The `os` module provides functions to interact with the operating
      system, including file/directory operations such as checking
      existence (`os.path.exists`), renaming, deleting, joining paths,
      listing directory contents, and getting file size.

23. Challenges associated with memory management in Python?
    - Reference cycles that delay collection, memory fragmentation, high
      memory overhead of Python objects, hidden memory leaks via global
      caches or unclosed resources, and the GIL adding complexity when
      paired with multithreading.

24. How do you raise an exception manually in Python?
    - Using the `raise` keyword, e.g. `raise ValueError("Invalid input")`.

25. Why is it important to use multithreading in certain applications?
    - Multithreading helps applications stay responsive and efficient when
      tasks are I/O-bound (e.g. network requests, file I/O), since threads
      can wait on I/O concurrently rather than blocking the whole program
      sequentially.
"""


# ==============================================================================
# PART B: PRACTICAL QUESTIONS
# ==============================================================================

# ------------------------------------------------------------------------------
# Q1. How can you open a file for writing in Python and write a string to it?
# ------------------------------------------------------------------------------
def q1_write_string_to_file():
    with open(path("q1.txt"), "w") as f:
        f.write("Hello, this is a sample string written to a file.")
    print("Q1: String written to q1.txt")


# ------------------------------------------------------------------------------
# Q2. Write a Python program to read the contents of a file and print each line.
# ------------------------------------------------------------------------------
def q2_read_and_print_lines():
    with open(path("q1.txt"), "r") as f:
        for line in f:
            print(line.rstrip())


# ------------------------------------------------------------------------------
# Q3. How would you handle a case where the file doesn't exist while trying to
#     open it for reading?
# ------------------------------------------------------------------------------
def q3_handle_missing_file():
    try:
        with open(path("does_not_exist.txt"), "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("Q3: Error - the file does not exist.")


# ------------------------------------------------------------------------------
# Q4. Write a Python script that reads from one file and writes its content to
#     another file.
# ------------------------------------------------------------------------------
def q4_copy_file():
    source, destination = path("q1.txt"), path("q4_copy.txt")
    with open(source, "r") as src, open(destination, "w") as dst:
        dst.write(src.read())
    print("Q4: Content copied to q4_copy.txt")


# ------------------------------------------------------------------------------
# Q5. How would you catch and handle division by zero error in Python?
# ------------------------------------------------------------------------------
def q5_divide_by_zero():
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Q5: Error - division by zero is not allowed.")


# ------------------------------------------------------------------------------
# Q6. Write a Python program that logs an error message to a log file when a
#     division by zero exception occurs.
# ------------------------------------------------------------------------------
def q6_log_division_error():
    logger = logging.getLogger("q6_logger")
    logger.setLevel(logging.ERROR)
    handler = logging.FileHandler(path("q6_error.log"))
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)

    try:
        10 / 0
    except ZeroDivisionError as e:
        logger.error("Division by zero occurred: %s", e)
        print("Q6: Error logged to q6_error.log")

    logger.removeHandler(handler)
    handler.close()


# ------------------------------------------------------------------------------
# Q7. How do you log information at different levels (INFO, ERROR, WARNING) in
#     Python using the logging module?
# ------------------------------------------------------------------------------
def q7_log_different_levels():
    logger = logging.getLogger("q7_logger")
    logger.setLevel(logging.DEBUG)
    handler = logging.FileHandler(path("q7_levels.log"))
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)

    logger.info("This is an INFO message.")
    logger.warning("This is a WARNING message.")
    logger.error("This is an ERROR message.")

    print("Q7: INFO, WARNING, ERROR messages logged to q7_levels.log")
    logger.removeHandler(handler)
    handler.close()


# ------------------------------------------------------------------------------
# Q8. Write a program to handle a file opening error using exception handling.
# ------------------------------------------------------------------------------
def q8_handle_file_open_error():
    try:
        with open(path("missing_file.txt"), "r") as f:
            f.read()
    except FileNotFoundError as e:
        print(f"Q8: Could not open file - {e}")


# ------------------------------------------------------------------------------
# Q9. How can you read a file line by line and store its content in a list in
#     Python?
# ------------------------------------------------------------------------------
def q9_read_lines_into_list():
    with open(path("q1.txt"), "r") as f:
        lines = f.readlines()
    print("Q9: Lines stored in list:", lines)
    return lines


# ------------------------------------------------------------------------------
# Q10. How can you append data to an existing file in Python?
# ------------------------------------------------------------------------------
def q10_append_to_file():
    with open(path("q1.txt"), "a") as f:
        f.write("\nThis line was appended.")
    print("Q10: Data appended to q1.txt")


# ------------------------------------------------------------------------------
# Q11. Write a Python program that uses a try-except block to handle an error
#      when attempting to access a dictionary key that doesn't exist.
# ------------------------------------------------------------------------------
def q11_handle_key_error():
    data = {"name": "Alice", "age": 30}
    try:
        print(data["address"])
    except KeyError:
        print("Q11: Error - the key 'address' does not exist in the dictionary.")


# ------------------------------------------------------------------------------
# Q12. Write a program that demonstrates using multiple except blocks to handle
#      different types of exceptions.
# ------------------------------------------------------------------------------
def q12_multiple_except_blocks():
    values = ["10", "abc", 0]
    for v in values:
        try:
            print(100 / int(v))
        except ValueError:
            print(f"Q12: ValueError - '{v}' could not be converted to an integer.")
        except ZeroDivisionError:
            print("Q12: ZeroDivisionError - cannot divide by zero.")


# ------------------------------------------------------------------------------
# Q13. How would you check if a file exists before attempting to read it in
#      Python?
# ------------------------------------------------------------------------------
def q13_check_file_exists():
    file_path = path("q1.txt")
    if os.path.exists(file_path):
        print(f"Q13: '{file_path}' exists.")
    else:
        print(f"Q13: '{file_path}' does not exist.")


# ------------------------------------------------------------------------------
# Q14. Write a program that uses the logging module to log both informational
#      and error messages.
# ------------------------------------------------------------------------------
def q14_log_info_and_error():
    logger = logging.getLogger("q14_logger")
    logger.setLevel(logging.DEBUG)
    handler = logging.FileHandler(path("q14_info_error.log"))
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)

    logger.info("Program started successfully.")
    try:
        1 / 0
    except ZeroDivisionError as e:
        logger.error("An error occurred: %s", e)

    print("Q14: Info and error messages logged to q14_info_error.log")
    logger.removeHandler(handler)
    handler.close()


# ------------------------------------------------------------------------------
# Q15. Write a Python program that prints the content of a file and handles the
#      case when the file is empty.
# ------------------------------------------------------------------------------
def q15_print_or_handle_empty_file():
    empty_path = path("q15_empty.txt")
    open(empty_path, "w").close()  # create an empty file for the demo

    with open(empty_path, "r") as f:
        content = f.read()
        if not content:
            print("Q15: The file is empty.")
        else:
            print(content)


# ------------------------------------------------------------------------------
# Q16. Demonstrate how to use memory profiling to check the memory usage of a
#      small program.
# ------------------------------------------------------------------------------
def q16_memory_profiling():
    """
    Note: The 'memory_profiler' package (pip install memory_profiler) provides
    a @profile decorator and `mprof` CLI for line-by-line memory profiling.
    Since that package may not be installed in every environment, this
    demonstration uses the built-in 'tracemalloc' module instead, which ships
    with Python and gives a similar capability.
    """
    import tracemalloc

    tracemalloc.start()
    numbers = [i ** 2 for i in range(100000)]  # sample memory-consuming task
    current, peak = tracemalloc.get_traced_memory()
    print(f"Q16: Current memory usage: {current / 1024:.2f} KB; Peak: {peak / 1024:.2f} KB")
    tracemalloc.stop()
    del numbers


# ------------------------------------------------------------------------------
# Q17. Write a Python program to create and write a list of numbers to a file,
#      one number per line.
# ------------------------------------------------------------------------------
def q17_write_numbers_to_file():
    numbers = list(range(1, 11))
    with open(path("q17_numbers.txt"), "w") as f:
        for n in numbers:
            f.write(f"{n}\n")
    print("Q17: Numbers 1-10 written to q17_numbers.txt")


# ------------------------------------------------------------------------------
# Q18. How would you implement a basic logging setup that logs to a file with
#      rotation after 1MB?
# ------------------------------------------------------------------------------
def q18_rotating_log_setup():
    from logging.handlers import RotatingFileHandler

    logger = logging.getLogger("q18_logger")
    logger.setLevel(logging.INFO)
    handler = RotatingFileHandler(
        path("q18_rotating.log"), maxBytes=1 * 1024 * 1024, backupCount=3
    )
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)

    logger.info("This log file rotates automatically after it reaches 1MB.")
    print("Q18: Rotating log handler configured (rotates after 1MB, keeps 3 backups)")
    logger.removeHandler(handler)
    handler.close()


# ------------------------------------------------------------------------------
# Q19. Write a program that handles both IndexError and KeyError using a
#      try-except block.
# ------------------------------------------------------------------------------
def q19_handle_index_and_key_error():
    my_list = [1, 2, 3]
    my_dict = {"a": 1}

    try:
        print(my_list[10])
    except IndexError:
        print("Q19: IndexError - list index out of range.")

    try:
        print(my_dict["b"])
    except KeyError:
        print("Q19: KeyError - key not found in dictionary.")


# ------------------------------------------------------------------------------
# Q20. How would you open a file and read its contents using a context manager
#      in Python?
# ------------------------------------------------------------------------------
def q20_context_manager_read():
    with open(path("q1.txt"), "r") as f:
        content = f.read()
    print("Q20: File read using a context manager:")
    print(content)


# ------------------------------------------------------------------------------
# Q21. Write a Python program that reads a file and prints the number of
#      occurrences of a specific word.
# ------------------------------------------------------------------------------
def q21_count_word_occurrences(word="line"):
    with open(path("q1.txt"), "r") as f:
        content = f.read().lower()
    count = content.split().count(word.lower())
    print(f"Q21: The word '{word}' occurs {count} time(s) in the file.")
    return count


# ------------------------------------------------------------------------------
# Q22. How can you check if a file is empty before attempting to read its
#      contents?
# ------------------------------------------------------------------------------
def q22_check_file_empty():
    file_path = path("q15_empty.txt")
    if os.path.exists(file_path) and os.path.getsize(file_path) == 0:
        print("Q22: The file is empty.")
    else:
        print("Q22: The file is not empty (or doesn't exist).")


# ------------------------------------------------------------------------------
# Q23. Write a Python program that writes to a log file when an error occurs
#      during file handling.
# ------------------------------------------------------------------------------
def q23_log_file_handling_error():
    logger = logging.getLogger("q23_logger")
    logger.setLevel(logging.ERROR)
    handler = logging.FileHandler(path("q23_file_errors.log"))
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)

    try:
        with open(path("nonexistent_file.txt"), "r") as f:
            f.read()
    except FileNotFoundError as e:
        logger.error("File handling error: %s", e)
        print("Q23: File handling error logged to q23_file_errors.log")

    logger.removeHandler(handler)
    handler.close()


# ==============================================================================
# RUN ALL PRACTICAL DEMONSTRATIONS
# ==============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("Running all practical question demonstrations...")
    print("=" * 70)

    q1_write_string_to_file()
    q2_read_and_print_lines()
    q3_handle_missing_file()
    q4_copy_file()
    q5_divide_by_zero()
    q6_log_division_error()
    q7_log_different_levels()
    q8_handle_file_open_error()
    q9_read_lines_into_list()
    q10_append_to_file()
    q11_handle_key_error()
    q12_multiple_except_blocks()
    q13_check_file_exists()
    q14_log_info_and_error()
    q15_print_or_handle_empty_file()
    q16_memory_profiling()
    q17_write_numbers_to_file()
    q18_rotating_log_setup()
    q19_handle_index_and_key_error()
    q20_context_manager_read()
    q21_count_word_occurrences()
    q22_check_file_empty()
    q23_log_file_handling_error()

    print("=" * 70)
    print(f"All sample files and logs were created inside: {DATA_DIR}")
    print("=" * 70)
