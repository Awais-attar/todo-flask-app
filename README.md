# 🚀 Advanced Animated Todo Flask App

An upgraded and modern version of my original Todo Flask App built using Flask, MySQL, HTML, CSS, and JavaScript.

This project includes interactive animations, glassmorphism UI, responsive design, and full database integration for a professional user experience.

---

# ✨ Features

## ✅ Core Features

* Add Tasks
* Delete Tasks
* Mark Tasks as Completed
* Task Status System
* Due Date Support
* Priority Levels (Low / Medium / High)

---

# 🎨 UI & Animation Features

* Modern Glassmorphism Design
* Interactive Hover Effects
* Anti-Gravity Floating Animation
* Responsive Layout
* Smooth Card Animations
* Dynamic Background Effects
* Mouse Interaction Animation

---

# 🛠 Tech Stack

## Frontend

* HTML5
* CSS3
* JavaScript

## Backend

* Python Flask

## Database

* MySQL

---

# 📂 Project Structure

```bash
todo-flask-app/

│
├── app.py
├── database.sql
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Awais-attar/todo-flask-app.git
```

---

## 2️⃣ Open Project Folder

```bash
cd todo-flask-app
```

---

## 3️⃣ Install Dependencies

```bash
pip install flask flask-mysqldb
```

---

# 🗄 Database Setup

Open MySQL Workbench and run:

```sql
CREATE DATABASE todo_app;

USE todo_app;

CREATE TABLE tasks (

    id INT AUTO_INCREMENT PRIMARY KEY,

    title VARCHAR(255),

    priority VARCHAR(50),

    due_date DATE NULL,

    status VARCHAR(50)

);
```

---

# 🔑 MySQL Configuration

Update your MySQL password inside `app.py`

```python
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'YOUR_PASSWORD'
app.config['MYSQL_DB'] = 'todo_app'
```

---

# ▶️ Run Project

```bash
python app.py
```

---

# 🌐 Open Browser

```bash
http://127.0.0.1:5000
```

---

# 📸 Preview Features

* Animated Task Cards
* Floating UI Effects
* Professional Dashboard
* Interactive Buttons
* Dynamic Status Updates

---

# 🚀 Future Enhancements

* User Authentication
* AI Task Suggestions
* Drag & Drop Tasks
* Dark / Light Mode
* Email Notifications
* Calendar Integration
* Productivity Analytics Dashboard

---

# 📌 Git Workflow Used

This project upgrade was developed using a separate feature branch:

```bash
advanced-ui-upgrade
```

to preserve the original project version and demonstrate professional Git branching workflow.

---

# 👨‍💻 Author

## Attar Mohammad Awais

GitHub:
https://github.com/Awais-attar

---

# ⭐ If you like this project

Give this repository a star ⭐
