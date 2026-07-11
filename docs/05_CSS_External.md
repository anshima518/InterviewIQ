# InterviewIQ Documentation

# Chapter 5: External CSS (Professional Structure)

---

# =========================
# 1. THEORY (UNDERSTANDING)
# =========================

## What is External CSS?

External CSS means writing CSS in a separate file instead of inside HTML.

Example:
```
static/style.css
```

---

## Why do we use External CSS?

We use external CSS because:

- Keeps HTML clean
- Makes code reusable
- Easier to maintain
- Used in real-world projects

---

## What is Separation of Concerns?

It means dividing responsibilities:

- HTML → Structure
- CSS → Design
- Python → Logic

This is a professional coding standard.

---

## Flask Folder Rule

Flask automatically recognizes:

- templates/ → HTML files
- static/ → CSS, JS, images

---

# =========================
# 2. CODE EXPLANATION
# =========================

## Step 1: CSS File (style.css)

📁 static/style.css

This file contains all styling.

Example:

```css
body {
    margin: 0;
    font-family: Arial;
    background: #0f172a;
    color: white;
}
```

### Explanation:

- margin: 0 → removes default spacing
- font-family → sets text style
- background → dark theme color
- color → text color white

---

### Container Styling

```css
.container {
    text-align: center;
    padding-top: 120px;
}
```

Explanation:
- Centers content
- Adds space from top

---

### Button Styling

```css
.btn {
    background: #3b82f6;
    padding: 12px 24px;
    border-radius: 8px;
}
```

Explanation:
- Blue color button
- Padding increases size
- Rounded corners for modern look

---

### Hover Effect

```css
.btn:hover {
    background: #2563eb;
}
```

Explanation:
- Changes color when mouse is on button
- Improves user experience

---

### Flexbox for Cards

```css
.card {
    display: flex;
    justify-content: center;
    gap: 20px;
}
```

Explanation:
- display: flex → items in row
- justify-content → center alignment
- gap → spacing between cards

---

### Card Design

```css
.box {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
}
```

Explanation:
- Dark card background
- Padding inside box
- Rounded corners for UI style

---

## Step 2: HTML Connection

We connect CSS using Flask:

```html
<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
```

### Explanation:

- Flask finds file inside static folder
- url_for() ensures correct path
- This connects HTML + CSS

---

# =========================
# 3. INTERVIEW QUESTIONS
# =========================

---

## Q1: What is External CSS?

**Answer:**
External CSS is writing styling code in a separate file instead of inside HTML.

---

## Q2: Why use External CSS?

**Answer:**
Because it makes code cleaner, reusable, and easier to maintain.

---

## Q3: What is static folder in Flask?

**Answer:**
It stores CSS, JavaScript, and images.

---

## Q4: What is url_for()?

**Answer:**
It generates correct file paths for static files in Flask.

---

## Q5: What is Flexbox?

**Answer:**
Flexbox is a CSS layout system used to arrange elements in rows or columns.

---

## Q6: Why do we separate HTML and CSS?

**Answer:**
To follow separation of concerns and make code scalable.

---

# =========================
# SUMMARY
# =========================

✔ External CSS improves structure  
✔ Flask uses static/ for assets  
✔ Flexbox helps layout design  
✔ Hover improves UI experience  
✔ url_for connects frontend assets  
```