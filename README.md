# TO-DO LIST MANAGER

#### Video Demo: <https://youtu.be/3Hc2IgMgt1M>

#### Description:

This project is a command-line To-Do List Manager written in Python for my CS50P final project.

The purpose of this project is to help users manage their daily tasks using a simple terminal-based interface. Users can create tasks, edit them, delete them, view all saved tasks, and mark tasks as completed. All task data is stored permanently inside a CSV file, so the information remains available even after closing the program.

The main file of the project is `project.py`. This file contains the full logic of the application including the menu system and all task operations. The program starts from the `main()` function, where the user chooses actions from a menu.

The available features are:

* Create a new task
* Delete a task
* Edit an existing task
* View all tasks
* Mark a task as completed
* Exit the program

Each task contains the following fields:

* ID
* Title
* Description
* Time Created
* Target Day
* Due Date
* Status

I used CSV storage because it is simple, lightweight, and does not require external databases like SQLite or MySQL. This makes the project easier to run for beginners while still supporting persistent data storage.

Each task receives a unique ID automatically using the `get_next_id()` function. This function reads the last row of the CSV file and increases the ID by one. This prevents duplicate IDs even after restarting the program.

One design choice I made was adding both "Target Day" and "Due Date". The user enters how many days they need to complete the task, and the program automatically calculates the exact due date using Python’s `datetime` module. This makes the project more practical and realistic.

Another important feature is task completion. I created a separate `complete()` function instead of placing it inside the edit menu. I chose this because changing task status is logically different from editing the title or description, and keeping them separate improves usability and code organization.

I also refactored the editing system by creating a single reusable function called `edit_field()` instead of writing separate large functions for title, description, and target day. This made the code cleaner and easier to maintain.

The second required file is `test_project.py`, which contains pytest tests for important functions such as `get_next_id()` and `reader()`. These tests help verify that the project works correctly and follows CS50P requirements.

Since this project only uses Python built-in libraries (`csv`, `datetime`, and `os`), the `requirements.txt` file can remain empty because no external pip-installable packages are needed.

This project helped me practice file handling, CSV processing, functions, loops, conditionals, exception handling, and program structure. It is much larger than the regular problem set assignments and represents my progress throughout the course.