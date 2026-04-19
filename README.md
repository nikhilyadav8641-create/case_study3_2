# case_study3_2

# 📝 To-Do Notes Builder (Python File Handling)

## 📌 Overview

This project is a **To-Do Notes Builder** developed in Python using **file handling**.
It allows users to manage their daily tasks efficiently by performing operations like adding, viewing, updating, deleting, and searching tasks.

All data is stored in a file (`tasks.txt`), ensuring **persistent storage** even after the program is closed.

---

## 🎯 Objectives

* Implement file handling operations (`open`, `read`, `write`, `append`)
* Build a real-world **CRUD-based application**
* Store and manage data without using a database
* Practice structured programming in Python

---

## ⚙️ Features

### ✔ Add Task

* Enter:

  * Task ID
  * Description
  * Status (Pending/Completed)

### ✔ View Tasks

* Displays all stored tasks in a structured format

### ✔ Update Task

* Modify:

  * Task description
  * Task status

### ✔ Delete Task

* Remove task using Task ID

### ✔ Search Task

* Search by:

  * Task ID
  * Keyword in description

---

## 🗂️ File Structure

```
project-folder/
│
├── todo.py        # Main Python file
└── tasks.txt      # Stores all tasks
```

---

## 📄 Data Storage Format

Each task is stored in `tasks.txt` as:

```
TaskID|Description|Status
```

### Example:

```
101|Complete Python assignment|Pending
102|Submit report|Completed
```

---

## ▶️ How to Run

1. Save your code in a file:

   ```bash
   todo.py
   ```

2. Run the program:

   ```bash
   python3 todo.py
   ```

---

## 🖥️ Sample Menu

```
===== To-Do Notes Builder =====
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Exit
```

---

## 🔧 File Handling Operations Used

| Operation     | Purpose                      |
| ------------- | ---------------------------- |
| `open()`      | Open file                    |
| `"r"` mode    | Read tasks                   |
| `"w"` mode    | Rewrite file (update/delete) |
| `"a"` mode    | Append new tasks             |
| `readlines()` | Read all tasks               |

---

## 🚀 Advantages

* Simple and lightweight
* Persistent storage without database
* Easy to understand and modify
* Works on any system with Python

---

## ⚠️ Limitations

* No duplicate Task ID check
* No error handling for invalid input
* Data stored in plain text (not secure)

---

## 🔮 Future Enhancements

* Add validation for unique Task ID
* Improve UI (GUI using Tkinter)
* Store data in JSON or database
* Add deadline and priority features
* Export tasks to PDF

---

## 📚 Conclusion

This project demonstrates how file handling can be used to build a real-world application. It provides a simple solution for managing daily tasks while ensuring data persistence and ease of use.

---

## 👨‍💻 Author

**Nikhil Yadav**
