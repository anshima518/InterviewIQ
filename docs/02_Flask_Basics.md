# InterviewIQ Documentation

# Chapter 2: Flask Basics

---

# Learning Objectives

By the end of this chapter, I should understand:

- What is Flask?
- Why do we use Flask?
- How Flask works internally
- What is WSGI?
- What is an Application Object?
- What is a Route?
- What is a Request?
- What is a Response?
- Flask Request Lifecycle
- Running the first Flask application

---

# 1. What is Flask?

Flask is a lightweight Python web framework used to build web applications and REST APIs.

It provides tools for:

- URL Routing
- Request Handling
- Response Generation
- HTML Template Rendering
- Static File Management
- Session Management

Flask itself is minimal. Additional features can be added through extensions.

---

## Definition

Flask is a micro web framework written in Python that follows the WSGI standard.

---

## Why is Flask called a Micro Framework?

"Micro" does NOT mean Flask is small or weak.

It means Flask includes only the core components required for web development.

Features like:

- Authentication
- ORM
- Admin Panel

can be added separately when needed.

---

## Interview Question

### Why is Flask called a Micro Framework?

Answer:

Flask is called a micro framework because it provides only the essential components required to build web applications, allowing developers to add additional features through extensions.

---

# 2. Why Flask for InterviewIQ?

InterviewIQ requires:

✓ AI Integration

✓ REST APIs

✓ Resume Upload

✓ GitHub API

✓ Database

✓ Authentication

✓ Dashboard

Flask is flexible enough to support all these modules without unnecessary complexity.

---

# 3. Flask Architecture

```
          Browser
              │
      HTTP Request
              │
              ▼
         Flask Server
              │
         URL Routing
              │
              ▼
      Python Function
              │
      Business Logic
              │
       Database / AI
              │
              ▼
      HTML / JSON Response
              │
              ▼
          Browser
```

---

# 4. What is WSGI?

WSGI stands for:

Web Server Gateway Interface

It is a standard that defines communication between:

Python Application

and

Web Server

Without WSGI:

The web server would not know how to execute Python code.

---

## Example

Browser

↓

Gunicorn

↓

WSGI

↓

Flask

↓

Python Code

---

## Interview Question

### What is WSGI?

Answer:

WSGI is the standard interface between Python web applications and web servers. It enables servers such as Gunicorn or uWSGI to communicate with Flask applications.

---

# 5. First Flask Application

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to InterviewIQ"

if __name__ == "__main__":
    app.run(debug=True)
```

---

# 6. Code Explanation

## Line 1

```python
from flask import Flask
```

Imports the Flask class.

---

## Line 2

```python
app = Flask(__name__)
```

Creates the Flask application object.

The application object stores:

- Routes
- Configuration
- Templates
- Extensions
- Request Handling

---

### Why __name__?

Python automatically assigns a value to `__name__`.

Flask uses it to locate:

- templates/
- static/

folders.

---

## Interview Question

Why do we pass __name__?

Answer:

It helps Flask identify the application's root directory so it can correctly locate templates and static files.

---

## Route

```python
@app.route("/")
```

A route maps a URL to a Python function.

Example

| URL | Function |
|------|----------|
| / | home() |
| /login | login() |
| /about | about() |

---

## Function

```python
def home():
```

This function executes whenever the user visits "/".

---

## Response

```python
return "Welcome"
```

The browser receives this response.

The response may be:

- HTML
- JSON
- Image
- PDF
- File Download

---

## Main Block

```python
if __name__ == "__main__":
```

This ensures the Flask server starts only when the file is executed directly.

---

## Debug Mode

```python
app.run(debug=True)
```

Debug mode provides:

- Auto Reload
- Detailed Error Messages
- Faster Development

Never use debug=True in production.

---

# 7. Request Lifecycle

```
Browser

↓

HTTP Request

↓

Flask Server

↓

Route

↓

Python Function

↓

Business Logic

↓

Database / AI

↓

Response

↓

Browser
```

---

# 8. Request vs Response

Request

Sent by Browser

Contains:

- URL
- Headers
- Cookies
- Body

---

Response

Sent by Flask

Contains:

- HTML
- JSON
- Images
- Status Code

---

# 9. Common Flask Objects

Application Object

Represents the Flask application.

Route

Maps URLs to functions.

Request

Contains client data.

Response

Returned back to the browser.

Session

Stores user-specific information.

Template

HTML page rendered by Flask.

Static Files

CSS, JavaScript, Images.

---

# 10. Interview Questions

Easy

- What is Flask?
- Why Flask?
- Why is Flask called Micro?
- What is Routing?
- What is Request?
- What is Response?

Intermediate

- Explain Flask Architecture.
- Explain Flask Request Lifecycle.
- Why do we use __name__?
- Explain debug mode.

Advanced

- Explain WSGI.
- How does Flask find templates?
- Explain how Flask processes an incoming HTTP request.

---

# Summary

I learned

✓ Flask

✓ WSGI

✓ Routing

✓ Request

✓ Response

✓ Application Object

✓ Request Lifecycle

✓ Debug Mode

---

# Revision Sheet

Keywords

Flask

WSGI

Route

Application Object

Request

Response

Template

Static Files

Debug Mode

---

# Assignment

1. Explain Flask in your own words.

2. Draw Flask Architecture.

3. Draw Request Lifecycle.

4. Explain WSGI.

5. Explain app = Flask(__name__).

6. Explain @app.route("/").

7. Explain debug=True.

---

# Progress

✅ Chapter 2 Completed