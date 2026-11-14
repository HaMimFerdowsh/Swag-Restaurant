# 🍽️ Restaurant Management System

### A command-line app to run a restaurant: manage the menu, staff and customer orders.

> Built with **Python** and **Object-Oriented Programming**. Pick your role, follow the menu, and manage everything right from the terminal.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OOP](https://img.shields.io/badge/Object_Oriented-8A2BE2?style=for-the-badge)
![CLI](https://img.shields.io/badge/Command_Line-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)

---

## 🌟 Overview

This project simulates how a small restaurant works. When the program starts, you choose to enter as a **Customer** or an **Admin**, and each role gets its own menu with the actions they need.

No database, no framework, no extra installation. Just Python and a terminal.

---

## ✨ Features

### 🙋 Customer

| | Action | Description |
|---|---|---|
| 📖 | **View Menu** | See every food item the restaurant offers |
| 🛒 | **Add to Cart** | Choose an item and the quantity you want |
| 🧾 | **View Cart** | Check what you have picked so far |
| 💳 | **Pay Bill** | Pay for your order |

### 🛠️ Admin

| | Action | Description |
|---|---|---|
| ➕ | **Add New Item** | Add a food item with its price and quantity |
| 👨‍🍳 | **Add Employee** | Save an employee's name, contact, age, designation, salary and address |
| 👥 | **View Employees** | See the full staff list |
| 📋 | **View Items** | See every item on the menu |
| 🗑️ | **Delete Item** | Remove an item from the menu |

---

## 🧭 How It Works

```mermaid
flowchart TD
    A[🍽️ Start] --> B{Who are you?}
    B -->|Customer| C[Enter your details]
    B -->|Admin| D[Enter your details]
    C --> E[📖 View menu]
    E --> F[🛒 Add to cart]
    F --> G[🧾 View cart]
    G --> H[💳 Pay bill]
    D --> I[➕ Manage items]
    D --> J[👨‍🍳 Manage employees]
```

---

## 🖥️ What It Looks Like

```
Welcome
1. Customar
2. Admin
3. Exit
Enter your choice:
```

After choosing a role, you enter your name, email, phone and address, and the role's menu appears:

```
Welcome <name>
1. View Menu
2. Add item to cart
3. View Cart
4. PayBill
5. Exit
```

---

## 🧱 Code Design

The project is split into small files, each with one clear job.

| File | Responsibility |
|---|---|
| `main.py` | Starts the app and shows the Customer and Admin menus |
| `user.py` | User types: `Customer`, `Admin` and `Employee` |
| `restourant.py` | The restaurant itself, which holds the menu and employees |
| `menu.py` | The menu and its food items |
| `food_item.py` | A single food item with its name, price and quantity |
| `orders.py` | Customer orders |

---

## 🧰 Tech Stack

| Purpose | Technology |
|---|---|
| 💻 Language | Python 3 |
| 🧩 Approach | Object-Oriented Programming |
| 🖥️ Interface | Terminal (command line) |
| 📦 Dependencies | None |

---

## 📁 Project Structure

```
Restaurant-management-System/
├── main.py          # Entry point
├── user.py          # Customer, Admin, Employee
├── restourant.py    # Restaurant
├── menu.py          # Menu
├── food_item.py     # Food item
└── orders.py        # Orders
```
