import sqlite3

def get_connection():
    """Connects to SQLite database and enables foreign key support."""
    conn = sqlite3.connect("task_manager.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    """Creates the necessary tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL
        )
    ''')

    # Create Tasks table (linked to Users)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            user_id INTEGER,
            FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE
        )
    ''')

    conn.commit()
    conn.close()

# --- CRUD OPERATIONS ---

def add_user(username):
    """CREATE: Add a new user."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username) VALUES (?)", (username,))
        conn.commit()
        print(f"\n Success: User '{username}' added!")
    except sqlite3.IntegrityError:
        print(f"\n Error: User '{username}' already exists.")
    finally:
        conn.close()

def add_task(title, user_id):
    """CREATE: Add a new task assigned to a user."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO tasks (title, user_id) VALUES (?, ?)", (title, user_id))
        conn.commit()
        print(f"\n Success: Task '{title}' added!")
    except sqlite3.IntegrityError:
        print("\n Error: Invalid User ID. User does not exist.")
    finally:
        conn.close()

def view_tasks():
    """READ: View all tasks with assigned usernames using an INNER JOIN."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT tasks.task_id, tasks.title, tasks.status, users.username 
        FROM tasks 
        JOIN users ON tasks.user_id = users.user_id
    ''')
    
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("\n No tasks found.")
        return

    print("\n" + "="*50)
    print(f"{'Task ID':<10}{'Title':<20}{'Status':<12}{'Assigned To'}")
    print("="*50)
    for row in rows:
        print(f"{row[0]:<10}{row[1]:<20}{row[2]:<12}{row[3]}")
    print("="*50)

def update_task_status(task_id, new_status):
    """UPDATE: Update a task's status."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status = ? WHERE task_id = ?", (new_status, task_id))
    
    if cursor.rowcount > 0:
        conn.commit()
        print(f"\n Success: Task #{task_id} updated to '{new_status}'.")
    else:
        print("\n Error: Task ID not found.")
    conn.close()

def delete_task(task_id):
    """DELETE: Remove a task."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE task_id = ?", (task_id,))
    
    if cursor.rowcount > 0:
        conn.commit()
        print(f"\n Success: Task #{task_id} deleted.")
    else:
        print("\n Error: Task ID not found.")
    conn.close()

def view_users():
    """Helper function to view all registered users."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    print("\n--- Users List ---")
    if not users:
        print("No users added yet.")
    for u in users:
        print(f"ID: {u[0]} | Name: {u[1]}")

# --- COMMAND LINE INTERFACE (CLI) ---

def main():
    init_db()
    
    while True:
        print("\n=== TASK MANAGEMENT SYSTEM ===")
        print("1. Add User")
        print("2. Add Task")
        print("3. View All Tasks")
        print("4. Update Task Status")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()

        if choice == '1':
            name = input("Enter username: ").strip()
            if name:
                add_user(name)
        elif choice == '2':
            view_users()
            try:
                u_id = int(input("Enter User ID to assign task: "))
                title = input("Enter task title: ").strip()
                if title:
                    add_task(title, u_id)
            except ValueError:
                print("Invalid input! User ID must be a number.")
        elif choice == '3':
            view_tasks()
        elif choice == '4':
            try:
                t_id = int(input("Enter Task ID to update: "))
                print("Status options: 1. Pending  2. Completed")
                st_choice = input("Choice (1/2): ").strip()
                status = "Completed" if st_choice == '2' else "Pending"
                update_task_status(t_id, status)
            except ValueError:
                print("Invalid input! Task ID must be a number.")
        elif choice == '5':
            try:
                t_id = int(input("Enter Task ID to delete: "))
                delete_task(t_id)
            except ValueError:
                print("Invalid input! Task ID must be a number.")
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()