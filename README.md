# ATM Management System

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)

A Python project featuring **two ATM implementations**:
- a **Basic ATM simulator**
- an **Advanced ATM management system** with authentication, persistent storage, transaction history, and an admin panel.

---

## 📌 Overview

This repository demonstrates a step-by-step evolution from a simple console-based ATM to a more realistic system.

The **advanced implementation** (`atm-management-system.py`) includes:
- Object-Oriented Programming (OOP)
- JSON-based persistent user storage (`users.json`)
- User authentication
- Transaction history with timestamps
- Account locking after **3 failed login attempts**
- PIN management (change PIN)
- Administrator panel for user management (unlock/reset/delete)

---

## ✨ Features

### 🧾 Basic ATM Simulator (`atm-system-basic.py`)
- Check balance
- Deposit money
- Withdraw money
- Input validation

### 🏧 Advanced ATM Management System (`atm-management-system.py`)
- Create account (username + 4-digit PIN)
- Login with failed-attempt tracking
- Account locking after **3 incorrect PIN attempts**
- Admin unlock for locked accounts
- Persistent storage via `users.json`
- Transaction history with timestamps (deposit/withdraw)
- Change PIN (with validation)
- Admin panel:
  - View all users
  - View user details (balance, lock status, attempts, transaction count)
  - Unlock account
  - Reset account (balance + clear history)
  - Delete user

---

## 🧠 Technologies Used

- **Python 3** 
- **JSON** for persistent storage (`json` module)
- **DateTime** for timestamped transaction history (`datetime` module)

---

## 💡 Concepts Demonstrated

- Object-Oriented Programming (classes, methods)
- Console UI / menu-driven applications
- Authentication flows (login + account creation)
- State management and persistence
- Basic security logic (attempt limits + account locking)
- Data modeling using dictionaries + JSON serialization

---

## 🗂️ Repository Structure

```text
ATM-Simulator-Python/
├─ atm-management-system.py   # Advanced OOP ATM with admin panel + JSON persistence
├─ atm-system-basic.py         # Basic ATM simulator
├─ users.json                  # Persistent user database (used by advanced system)
└─ README.md                   # Project documentation
```

---

## 🛠️ Installation

1. Ensure you have **Python 3** installed.
2. Clone the repository:

```bash
git clone <your-repo-url>
cd ATM-Simulator-Python
```

No additional libraries are required.

---

## ▶️ Usage

### 1) Run the Advanced ATM Management System

```bash
python atm-management-system.py
```

Main menu:
- **1** Login
- **2** Create Account
- **3** Admin Login
- **4** Exit

### 2) Admin Credentials

The admin login is hard-coded for demonstration purposes:
- Username: `admin`
- Password: `admin123`

### 3) Run the Basic ATM Simulator

```bash
python atm-system-basic.py
```

---

## 🧭 Console Menus

### Advanced System — User Flow

1. **Create Account**
   - Enter full name
   - Create a username
   - Choose and confirm a **4-digit PIN**
   - Starts with a default balance of **1000**

2. **Login**
   - Enter username and PIN
   - After **3 failed attempts**, the account is locked

3. **ATM Menu** (after successful login)
   - Check Balance
   - Deposit
   - Withdraw
   - Transaction History (timestamped)
   - Change PIN
   - Logout

### Advanced System — Admin Panel

Admin menu options:
- View All Users
- View User Details
- Unlock Account
- Reset User Account
- Delete User
- Logout

---

## 🚀 Future Improvements

- Hash PINs instead of storing them as plain text (stronger security)
- Add transfer between users
- Improve transaction validation (max withdrawal rules, limits)
- Switch to a GUI or web-based interface
- Add more detailed audit logs
- Add automated tests (unit + integration)
