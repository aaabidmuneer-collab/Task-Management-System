# Task Management System

A Python & SQLite3 command-line application built to manage users and their assigned tasks.

## Features
- **Add Users**: Register new users in the database.
- **Add Tasks**: Assign tasks to existing users using Foreign Keys.
- **View Tasks**: Display all tasks along with assigned usernames using SQL `JOIN`.
- **Update Task**: Change task status between 'Pending' and 'Completed'.
- **Delete Task**: Remove tasks from the database.

## Database Schema
- **users**: `user_id` (Primary Key), `username`
- **tasks**: `task_id` (Primary Key), `title`, `status`, `user_id` (Foreign Key)

## How to Run
1. Make sure Python is installed.
2. Open terminal in the project directory.
3. Run: `python task_manager.py`