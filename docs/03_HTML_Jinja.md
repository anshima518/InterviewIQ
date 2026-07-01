# InterviewIQ Documentation

# Chapter 3: HTML Templates & Jinja2

---

# Learning Objectives

By the end of this chapter, I should understand:

- Why returning HTML strings is a bad practice
- What are Templates?
- What is Jinja2?
- render_template()
- Static Files
- Template Folder
- Dynamic HTML
- Variables in HTML
- Control Statements
- Template Inheritance

---

# 1. Why Not Return HTML Strings?

Earlier we wrote

```python
return "<h1>Welcome</h1>"
```

Although this works, it becomes difficult to maintain when the HTML grows to hundreds of lines.

Imagine creating an entire Amazon homepage inside a Python string.

That would be unreadable.

Instead, professional developers separate:

Python Logic

↓

HTML Design

---

## Good Practice

Python handles:

- Logic
- Database
- AI
- Authentication

HTML handles:

- User Interface

This separation is called

Separation of Concerns (SoC).

---

## Interview Question

Why should HTML not be written inside Python?

Answer:

Separating HTML from Python improves readability, maintainability, scalability, and teamwork. Designers can work on HTML while backend developers focus on business logic.

---

# 2. Templates

Templates are HTML files stored inside

templates/

Example

templates/

│

├── index.html

├── login.html

├── dashboard.html

├── upload.html

---

Flask automatically looks inside this folder.

---

# 3. What is Jinja2?

Jinja2 is Flask's default template engine.

It allows Python variables and logic to be used inside HTML.

Without Jinja:

HTML is static.

With Jinja:

HTML becomes dynamic.

---

Example

HTML

```
<h1>Hello</h1>
```

Jinja

```
<h1>Hello {{ name }}</h1>
```

If

name = "Anshima"

Output

```
Hello Anshima
```

---

Interview Question

What is Jinja2?

Answer:

Jinja2 is Flask's template engine that allows Python data and logic to be embedded inside HTML templates.

---

# 4. render_template()

Instead of returning HTML strings

We write

```python
return render_template("index.html")
```

Flask

↓

Searches templates/

↓

Finds index.html

↓

Converts Jinja into HTML

↓

Returns HTML

---

Interview Question

What does render_template() do?

Answer:

render_template() loads an HTML file from the templates directory, processes Jinja expressions, and returns the final HTML response to the browser.

---

# 5. Passing Variables

Python

```python
return render_template(
    "index.html",
    name="Anshima"
)
```

HTML

```html
<h1>Hello {{ name }}</h1>
```

Output

```
Hello Anshima
```

---

# 6. Jinja Syntax

Variables

```html
{{ variable }}
```

If Statement

```html
{% if score > 80 %}
Excellent
{% endif %}
```

Loop

```html
{% for skill in skills %}
{{ skill }}
{% endfor %}
```

---

# 7. Static Folder

Project

```
InterviewIQ

static/

css/

style.css

js/

script.js

images/

logo.png
```

Static files contain

- CSS
- JavaScript
- Images
- Icons

---

Interview Question

Why use the static folder?

Answer:

The static folder stores assets such as CSS, JavaScript, and images that are served directly by Flask.

---

# 8. Request Flow

Browser

↓

Flask

↓

Route

↓

render_template()

↓

Jinja

↓

HTML

↓

Browser

---

# 9. Template Inheritance

Instead of repeating

Header

Navbar

Footer

on every page,

Flask allows one base template.

base.html

↓

login.html

↓

dashboard.html

↓

upload.html

All inherit from

base.html

This saves code.

---

# Interview Questions

Easy

What is Jinja?

What are Templates?

Why render_template()?

Intermediate

Difference between static and templates?

How does Flask find templates?

Advanced

Explain Template Inheritance.

Explain Jinja rendering process.

---

# Summary

I learned

✓ Templates

✓ Jinja

✓ render_template()

✓ Static Folder

✓ Variables

✓ Loops

✓ Conditions

✓ Template Inheritance

---

# Assignment

1. Explain render_template().

2. Explain Jinja.

3. Difference between Templates and Static.

4. Draw the template rendering flow.

5. Why use Template Inheritance?

---

# Progress

✅ Chapter 3 Completed