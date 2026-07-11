# InterviewIQ Documentation

# Chapter 4: HTML & CSS UI Design (SaaS Landing Page)

---

# =========================
# 1. THEORY (CONCEPTS)
# =========================

## What is CSS?

CSS (Cascading Style Sheets) is used to design and style HTML elements.

HTML gives structure  
CSS gives design

---

## Why CSS is needed?

Without CSS:
- Website looks plain

With CSS:
- Website becomes modern and attractive

---

## What is Flexbox?

Flexbox is a CSS layout system used to arrange elements in rows or columns easily.

It helps in:
- Centering elements
- Creating layouts
- Aligning cards and buttons

---

## What is a SaaS UI?

SaaS (Software as a Service) UI follows:

- Hero Section
- Features Section
- Buttons (CTA)
- Clean layout
- Modern spacing

Examples:
- ChatGPT
- Notion
- Stripe

---

## Why Dark UI is used?

- Reduces eye strain
- Modern look
- Used in AI tools
- Professional SaaS standard

---

# =========================
# 2. CODE EXPLANATION
# =========================

## HTML Structure

```html
<!DOCTYPE html>
<html>
<head>
    <title>InterviewIQ</title>

    <style>
        body {
            margin: 0;
            font-family: Arial;
            background: #0f172a;
            color: white;
        }

        .container {
            text-align: center;
            padding-top: 120px;
        }

        h1 {
            font-size: 48px;
        }

        p {
            color: #cbd5e1;
        }

        .btn {
            margin-top: 20px;
            padding: 12px 24px;
            background: #3b82f6;
            border: none;
            color: white;
            border-radius: 8px;
            cursor: pointer;
        }

        .btn:hover {
            background: #2563eb;
        }

        .card {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-top: 50px;
        }

        .box {
            background: #1e293b;
            padding: 20px;
            border-radius: 12px;
            width: 200px;
        }
    </style>
</head>

<body>

    <div class="container">

        <h1>InterviewIQ 🚀</h1>

        <p>AI Interview Preparation Platform</p>

        <button class="btn">Start Practice</button>

        <div class="card">

            <div class="box">
                <h3>Resume Analyzer</h3>
                <p>Get AI feedback on your resume</p>
            </div>

            <div class="box">
                <h3>Mock Interview</h3>
                <p>Practice real interview questions</p>
            </div>

            <div class="box">
                <h3>GitHub Analysis</h3>
                <p>Improve your project profile</p>
            </div>

        </div>

    </div>

</body>
</html>
```

---

## Code Explanation (Line by Line)

### 1. DOCTYPE
```html
<!DOCTYPE html>
```
Tells browser this is HTML5 document.

---

### 2. HTML Tag
```html
<html>
```
Root of the webpage.

---

### 3. Head Section
```html
<head>
```
Contains metadata and styles.

---

### 4. Title
```html
<title>InterviewIQ</title>
```
Shown on browser tab.

---

### 5. Body Styling
```css
body {
    margin: 0;
    font-family: Arial;
    background: #0f172a;
    color: white;
}
```

- margin: removes space
- font-family: sets text style
- background: sets dark theme
- color: sets text color

---

### 6. Container
```css
.container {
    text-align: center;
    padding-top: 120px;
}
```

Centers content and adds spacing.

---

### 7. Heading
```css
h1 {
    font-size: 48px;
}
```

Makes title large.

---

### 8. Button
```css
.btn {
    background: #3b82f6;
    padding: 12px 24px;
}
```

Creates modern blue button.

Hover effect:
```css
.btn:hover {
    background: #2563eb;
}
```

---

### 9. Flexbox Cards
```css
.card {
    display: flex;
    justify-content: center;
    gap: 20px;
}
```

- flex: horizontal layout
- center: alignment
- gap: spacing

---

### 10. Card Box
```css
.box {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
}
```

Creates feature card UI.

---

# =========================
# 3. INTERVIEW QUESTIONS + ANSWERS
# =========================

---

## Q1: What is CSS?

**Answer:**
CSS is a styling language used to design and format HTML elements.

---

## Q2: What is Flexbox?

**Answer:**
Flexbox is a CSS layout system used to align elements in rows or columns easily.

---

## Q3: Why do we use CSS?

**Answer:**
To make websites visually appealing and user-friendly.

---

## Q4: What is SaaS UI?

**Answer:**
A SaaS UI is a modern web application interface used in software services like ChatGPT, Notion, etc.

---

## Q5: What is hover effect?

**Answer:**
A hover effect changes the style of an element when mouse is placed over it.

---

## Q6: Why use dark theme?

**Answer:**
It reduces eye strain and gives a modern professional look.

---

# =========================
# SUMMARY
# =========================

✔ Learned CSS basics  
✔ Understood Flexbox  
✔ Built SaaS UI structure  
✔ Understood cards and buttons  
✔ Separated theory, code, and interview prep  