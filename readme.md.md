<div align="center">

# -- ! PR7 Modular Packager ! --
### *Interactive Console-Based Python Modules & Package Demo*

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Modules](https://img.shields.io/badge/Modules-datetime%2Cmath%2Crandom%2Cuuid-FF6F00?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Console](https://img.shields.io/badge/Console-Interactive%20CLI-4CAF50?style=for-the-badge&logo=windowsterminal&logoColor=white)](https://www.python.org/)
[![Packages](https://img.shields.io/badge/Packages-Custom%20Python%20Package-9C27B0?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)

<br/>

> *"Modules turn scattered code into reusable building blocks."*

</div>

---

## 📋 Table of Contents

- [📌 Overview](#-overview)
- [🎯 Problem Statement](#-problem-statement)
- [✨ Key Features](#-key-features)
- [🏗️ Project Structure](#️-project-structure)
- [🔄 Project Workflow](#-project-workflow)
- [🕐 Part A — Date & Time / Math Module](#-part-a--date--time--math-module)
- [🎲 Part B — Random, UUID & File Module](#-part-b--random-uuid--file-module)
- [📦 Part C — Custom Package (`utility`)](#-part-c--custom-package-utility)
- [🛠️ Tech Stack](#️-tech-stack)
- [📈 Results & Insights](#-results--insights)
- [🏆 Advantages](#-advantages)
- [📄 License](#-license)
- [👤 Author](#-author)
- [🙏 Acknowledgements](#-acknowledgements)

---

## 📌 Overview

The **PR7 Modular Packager** is a beginner-friendly, menu-driven Python console application built to demonstrate how **built-in modules** (`datetime`, `math`, `random`, `uuid`) and **custom packages** work together in a single project. It also shows how to split logic across multiple files (`main.py`, `math_module.py`, `file_module.py`) and a dedicated package folder (`package/utility.py`) for clean, modular code organization.

This project is designed to:
- Practice importing and using standard library modules
- Learn how to structure a custom Python package with `__init__.py`
- Apply file handling (write/read/append) using Python's built-in file I/O
- Explore introspection with `dir()` to list available module attributes

---

## 🎯 Problem Statement

> **Objective:** Build a console-based menu system that showcases multiple Python modules and a custom package in action.

You are building a learning utility that lets a user pick from several categories — date/time, math operations, random utilities, unique IDs, and file operations — all through a single looping menu, backed by cleanly separated modules and a reusable package.

| 📂 Feature | 📄 Type | 🔍 Description |
|------------|---------|----------------|
| Date & Time | Module (`datetime`, `time`) | Shows current date/time, formatted date, countdown |
| Math Operations | Module (`math_module.py`) | Addition, square root, factorial, area of circle |
| Random Utilities | Package (`utility.py`) | Random number, OTP, password generator |
| UUID Generator | Package (`utility.py`) | Generates a unique UUID |
| File Handling | Module (`file_module.py`) | Write, read, and append to `data.txt` |
| Introspection | Built-in (`dir()`) | Lists all attributes of the `math` module |

The goal is to demonstrate **modular Python project design** through a clean, menu-driven interactive program.

---

## ✨ Key Features

| Feature | Description |
|--------|-------------|
| 🔁 **Infinite Menu Loop** | Program runs continuously until user selects Exit |
| 🕐 **Date & Time Tools** | Current timestamp, formatted date, and a live countdown |
| ➕ **Math Toolkit** | Addition, square root, factorial, and area of circle |
| 🎲 **Random Generators** | Random number, 4-digit OTP, and random password |
| 🆔 **UUID Generator** | Generates a universally unique identifier |
| 📁 **File Operations** | Write, read, and append text to `data.txt` |
| 🔍 **Module Introspection** | `dir(math)` lists all available math module attributes |
| 📦 **Custom Package** | `utility.py` is organized inside its own `package/` folder |
| ⚠️ **Invalid Input Handling** | Detects and reports invalid menu choices |

---

## 🏗️ Project Structure

```
📦 PR7_Moduler_Packager/
│
├── 📄 main.py               ← Entry point with the main menu loop
├── 📄 math_module.py        ← Addition, square root, factorial, area of circle
├── 📄 file_module.py        ← Write, read, and append file operations
├── 📄 data.txt              ← Sample data file used by file_module.py
│
├── 📁 package/
│   ├── 📄 __init__.py       ← Marks `package` as a Python package
│   └── 📄 utility.py        ← Random number, OTP, password, UUID generator
│
└── 🎥 p 7 explanation.webm  ← Recorded walkthrough of the project
```

---

## 🔄 Project Workflow

```
Program Start
      │
      ▼
┌─────────────────────────────┐
│   Display Main Menu         │  ← 1.DateTime 2.Math 3.Random 4.UUID 5.File 6.dir() 7.Exit
└────────────┬────────────────┘
             │
   ┌─────┬───┴───┬─────┬─────┐
   ▼     ▼       ▼     ▼     ▼
┌─────┐┌─────┐┌─────┐┌─────┐┌──────┐
│Date ││Math ││Rand ││UUID ││ File │
│Time ││ Ops ││ /OTP││     ││ R/W/A│
└──┬──┘└──┬──┘└──┬──┘└──┬──┘└──┬───┘
   │      │      │      │      │
   ▼      ▼      ▼      ▼      ▼
┌─────────────────────────────────┐
│     Print Result to Console     │
└────────────────┬─────────────────┘
                 │
                 ▼
         Loop Back to Menu
                 │
          (Choice: 7) Exit ✅
```

---

## 🕐 Part A — Date & Time / Math Module

### 📝 1. Date & Time (Choice 1)

> Uses `datetime.now()` for the current timestamp, `strftime()` for formatting, and a `time.sleep()`-based countdown.

**Logic:**
```python
print("current date and time:", datetime.now())
print("formatted date:", datetime.now().strftime("%d-%m-%y"))

for i in range(4, 0, -1):
    print(i)
    time.sleep(1)
```

---

### ➕ 2. Math Module (Choice 2)

> A dedicated `math_module.py` wraps common `math` library operations behind simple functions.

**Logic:**
```python
def addition():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print("addition =", num1 + num2)

def square_root():
    num = int(input("Enter number: "))
    print("square root =", math.sqrt(num))

def factorial():
    num = int(input("Enter number: "))
    print("factorial =", math.factorial(num))

def area_of_circle():
    radius = float(input("Enter radius: "))
    print("area of circle =", math.pi * radius * radius)
```

**Sample Output:**
```
Enter first number: 4
Enter second number: 6
addition = 10
```

---

## 🎲 Part B — Random, UUID & File Module

### 🎲 3. Random Utilities (Choice 3)

> Random number, OTP, and password generation live inside the custom `utility` package.

**Logic:**
```python
def random_number():
    print("Random Number =", random.randint(1, 100))

def otp():
    print("OTP =", random.randint(1000, 9999))

def password():
    password = ""
    for i in range(4):
        password += random.choice("abcdefghijklmnopqrstuvwxyz123456789")
    print("Password =", password)
```

---

### 🆔 4. UUID Generator (Choice 4)

> Generates a version-4 UUID using Python's built-in `uuid` module.

**Logic:**
```python
def unique_id():
    print("UUID =", uuid.uuid4())
```

---

### 📁 5. File Module (Choice 5)

> Demonstrates the three core file modes: write, read, and append.

**Logic:**
```python
def write_file():
    text = input("enter text:")
    file = open("data.txt", "w")
    file.write(text)
    file.close()
    print("file created successfully")

def read_file():
    file = open("data.txt", "r")
    print("\nfile Data:")
    print(file.read())
    file.close()

def append_file():
    text = input("enter new text:")
    file = open("data.txt", "a")
    file.write("\n" + text)
    file.close()
    print("Data appended successfully")
```

**Key Concepts Used:**

| Concept | Detail |
|---------|--------|
| ✍️ `"w"` mode | Overwrites `data.txt` with new text |
| 📖 `"r"` mode | Reads and prints existing file contents |
| ➕ `"a"` mode | Appends new text on a new line without erasing old data |

---

## 📦 Part C — Custom Package (`utility`)

### 🔍 6. Building a Package with `__init__.py`

> The `package/` folder becomes an importable Python package because it contains an `__init__.py` file. `utility.py` inside it holds all random-number and identifier logic, imported in `main.py` as:

```python
from package import utility
```

**Choice 6 — `dir()` Introspection:**
```python
elif choice == "6":
    print(dir(math))
```

> Lists every attribute and function available in the `math` module — useful for discovering built-in capabilities.

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| 🐍 **Python** | 3.8+ | Core programming language |
| 🕐 **datetime / time** | Built-in | Timestamps, formatting, countdown delays |
| 🧮 **math** | Built-in | Square root, factorial, pi, area calculations |
| 🎲 **random** | Built-in | Random numbers, OTP, password generation |
| 🆔 **uuid** | Built-in | Unique identifier generation |
| 📁 **File I/O** | Built-in | `open()`, `read()`, `write()`, `append` modes |
| 📦 **Custom Package** | Built-in | `package/__init__.py` + `package/utility.py` |

---

## 📈 Results & Insights

After running the program, the following outputs are produced:

- ✅ **Live Date & Time Display** — Current timestamp plus a formatted date and countdown
- 🧮 **Math Operations** — Addition, square root, factorial, and circle area on demand
- 🎲 **Random Utilities** — Random numbers, OTPs, and passwords generated instantly
- 🆔 **UUID Generation** — A fresh unique identifier on every request
- 📁 **Persistent File Storage** — `data.txt` updated via write/read/append operations
- 🔁 **Persistent Menu** — Program loops back after every task until manually exited
- ⚠️ **Error Feedback** — Invalid choices trigger a clear "invalid choice" message

---

## 🏆 Advantages

| Advantage | Detail |
|-----------|--------|
| 🎓 **Beginner Friendly** | Combines modules, packages, and file I/O in one project |
| 🧩 **Modular Design** | Logic is split across dedicated files instead of one script |
| 📦 **Real Package Structure** | Demonstrates a genuine importable Python package |
| 🖥️ **No External Dependencies** | Runs with pure Python standard library only |
| ⚡ **Lightweight** | Small set of files, instantly runnable from any terminal |
| 🧪 **Extensible** | Easy to add new modules or expand the `utility` package |
| 📖 **Readable Code** | Clear `if-elif-else` menu structure makes logic easy to follow |
| 🛡️ **Input Safety** | Invalid menu choices are caught and reported |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

```
MIT License — Free to use, modify, and distribute with attribution.
```

---

## 👤 Author

<div align="center">

### Vaidehi Vyas

[![GitHub](https://img.shields.io/badge/GitHub-yourhandle-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/isamaliya16)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayush-isamaliya-686533312/)

> *"Every big program starts with a single well-organized module."*

**🎓 Role:** Junior Python Developer | Programming Enthusiast \
**📍 Location:** India\
**🛠️ Skills:** Python · Modules · Packages · File Handling · CLI Applications

</div>

---

## 🙏 Acknowledgements

Special thanks to the following resources and communities that made this project possible:

- 📚 [Python Official Docs](https://docs.python.org/3/) — Official Python language reference
- 🕐 [Real Python — datetime](https://realpython.com/python-datetime/) — Working with dates and times
- 🧮 [Python math module docs](https://docs.python.org/3/library/math.html) — Standard library math reference
- 🎲 [Python random module docs](https://docs.python.org/3/library/random.html) — Randomization utilities
- 🆔 [Python uuid module docs](https://docs.python.org/3/library/uuid.html) — Unique identifier generation
- 📦 [Real Python — Packages](https://realpython.com/python-modules-packages/) — Modules and packages guide
- 💬 [Stack Overflow Community](https://stackoverflow.com/) — Problem-solving support

---

<div align="center">

---

🎥 **Project Demo / Explanation:** [View on Google Drive](https://drive.google.com/file/d/1u_N015m9F91ZuHdXP82zFMfS9VZGv7RY/view?usp=sharing)

🎥 **Additional Resource:** [View on Google Drive](https://drive.google.com/file/d/1oZHc4oH8cJYR25lSyg3V3kKNgQUrvUYy/view?usp=sharing)

---

*Made with ❤️ and ☕ — Last updated: 23 July, 2026*

</div>
