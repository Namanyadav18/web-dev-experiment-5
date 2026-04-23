# ✍️ Simple Blog Platform

A full-stack blog platform built with **Flask**, **HTML5**, **CSS3**, and **Jinja2 Templates**.

> Experiment 5 | Web Programming with Python & JavaScript Lab
> B.Tech Computer Science and Engineering | SOET

---

## 🚀 Features

- 📝 Create new blog posts
- 📰 Read & display all posts on home page
- ✏️ Edit existing posts (pre-filled form)
- 🗑️ Delete posts with confirmation
- 📅 Auto date on each post
- 📱 Fully responsive design
- 🎨 Clean styled UI with navigation

---

## 🗂️ Project Structure

```
simple_blog/
├── app.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── create.html
│   └── edit.html
└── static/
    └── style.css
```

---

## ⚙️ Setup & Run

### 1. Install Flask
```bash
pip install flask
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://127.0.0.1:5000/
```

---

## 🔌 Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Home — show all posts |
| GET/POST | `/create` | Create a new post |
| GET/POST | `/edit/<id>` | Edit existing post |
| GET | `/delete/<id>` | Delete a post |

---

## 👤 Author

**Naman**
B.Tech CSE | SOET
Experiment 5 | Web Programming Lab
