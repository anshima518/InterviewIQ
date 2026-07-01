# InterviewIQ Documentation

# Chapter 1: Project Setup

---

# Learning Objectives

By the end of this chapter, I should understand:

- What is a Web Application?
- What is Flask?
- What is a Framework?
- Why use Flask?
- What is a Virtual Environment?
- What is pip?
- What is requirements.txt?
- What is .gitignore?
- Project Folder Structure
- Running the first Flask application

---

# 1. What is a Web Application?

A web application is software that runs on a server and is accessed using a web browser.

Examples:

- Gmail
- Amazon
- Netflix
- LinkedIn

InterviewIQ is also a web application.

Instead of installing it on a user's computer, users open it inside a browser.

---

## How a Web Application Works

```
Browser
     │
     │ HTTP Request
     ▼
Flask Server
     │
     ▼
Python Code
     │
     ▼
HTML Response
     │
     ▼
Browser
```

---

## Interview Question

### What is a Web Application?

Answer:

A web application is software that runs on a web server. Users interact with it through a browser using the HTTP protocol. The server processes requests and returns responses such as HTML, JSON, or files.

---

# 2. What is a Framework?

A framework is a reusable software structure that provides predefined tools, libraries, and architecture to help developers build applications faster.

Without a framework:

- We write everything ourselves.

With a framework:

- Most common functionalities are already available.

Examples:

Python

- Flask
- Django
- FastAPI

JavaScript

- React
- Angular
- Vue

---

## Interview Question

### What is a Framework?

Answer:

A framework is a reusable software structure that provides tools and best practices for building applications efficiently.

---

# 3. Why Flask?

Flask is a lightweight Python web framework.

We selected Flask because:

- Easy to learn
- Lightweight
- Flexible
- Excellent for AI projects
- REST API friendly
- Industry standard for many small and medium applications

---

## Flask Advantages

✓ Lightweight

✓ Flexible

✓ Beginner Friendly

✓ Fast Development

✓ Huge Community

✓ AI Integration

---

## Flask Disadvantages

✗ Fewer built-in features than Django

✗ Large projects require more manual configuration

---

## Interview Question

### Why Flask instead of Django?

Answer:

Flask is lightweight and highly flexible. Since InterviewIQ is an AI-focused project, Flask allows us to include only the components we need while keeping the application simple and modular.

---

# 4. Project Structure

```
InterviewIQ/

│
├── backend/
├── frontend/
├── database/
├── docs/
├── models/
├── reports/
├── static/
├── templates/
├── uploads/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Folder Explanation

backend/

Contains backend business logic.

frontend/

Frontend components (later React).

database/

Database files.

docs/

Project documentation.

models/

Machine Learning models.

reports/

Generated reports.

uploads/

Uploaded resumes.

templates/

HTML pages.

static/

CSS, JavaScript, Images.

---

# 5. Virtual Environment

Command

```bash
python -m venv venv
```

Purpose

A virtual environment creates an isolated Python environment for one project.

Benefits

- No dependency conflicts
- Different projects can use different package versions
- Easy deployment
- Reproducible environments

---

## Command Breakdown

```bash
python -m venv venv
```

python

Runs the Python interpreter.

-m

Runs a Python module.

venv

Python's built-in virtual environment module.

last venv

The name of the folder to create.

---

## Virtual Environment Structure

```
venv/

├── Include/
├── Lib/
├── Scripts/
└── pyvenv.cfg
```

### Scripts/

Contains:

- python.exe
- pip.exe
- activate scripts

### Lib/

Contains installed Python packages.

### Include/

Contains C/C++ header files.

### pyvenv.cfg

Stores configuration information.

---

## Interview Question

### Why use a Virtual Environment?

Answer:

A virtual environment isolates project dependencies, prevents package conflicts, and makes applications portable.

---

# 6. pip

pip is Python's package manager.

It downloads libraries from the Python Package Index (PyPI).

Example

```bash
pip install flask
```

---

## Interview Question

### What is pip?

Answer:

pip is the official package manager for Python. It installs, updates, and manages third-party libraries.

---

# 7. requirements.txt

Command

```bash
pip freeze > requirements.txt
```

Purpose

Stores all installed package versions.

Example

```
Flask==3.x.x
Werkzeug==3.x.x
Jinja2==3.x.x
```

Another developer can recreate the same environment using

```bash
pip install -r requirements.txt
```

---

## Interview Question

### Why use requirements.txt?

Answer:

requirements.txt stores all dependencies with their versions, ensuring the project can be recreated consistently on another machine.

---

# 8. .gitignore

Purpose

Specifies files and folders that Git should ignore.

Common Entries

```
venv/
__pycache__/
.env
```

---

## Interview Question

### Why not upload venv to GitHub?

Answer:

The virtual environment can be recreated using requirements.txt. Uploading it increases repository size unnecessarily and makes the project platform-dependent.

---

# 9. Commands Used

Create Virtual Environment

```bash
python -m venv venv
```

Activate

```powershell
.\venv\Scripts\Activate.ps1
```

Install Flask

```bash
pip install flask
```

Save Dependencies

```bash
pip freeze > requirements.txt
```

Run Application

```bash
python app.py
```

---

# Summary

After this chapter I understand:

✓ Web Applications

✓ Frameworks

✓ Flask

✓ Virtual Environment

✓ pip

✓ requirements.txt

✓ .gitignore

✓ Project Structure

✓ Basic Flask Setup

---

# Revision Sheet

Keywords

- Flask
- Framework
- HTTP
- Browser
- Server
- Virtual Environment
- pip
- requirements.txt
- .gitignore

---

# Assignment

Explain in your own words:

1. Why do we use Flask?
2. Why do we need a virtual environment?
3. Why should venv not be uploaded to GitHub?
4. Explain `python -m venv venv`.
5. What is the purpose of requirements.txt?

---

# Progress

✅ Chapter 1 Completed