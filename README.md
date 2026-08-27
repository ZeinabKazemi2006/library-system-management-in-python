# 📚 Library Management System

A **console-based Library Management System** built with Python, focusing on **Object-Oriented Programming (OOP)** and real-world library workflows.

The system manages books, members, staff, borrowing, reservations, transactions, membership levels, and late-return penalties while persisting data using JSON files.

## Features

*  Add, remove, search, and manage books
*  User registration and login
*  Role-based users:
  * Manager
  * Librarian
  * Member
*  Borrow and return books
*  Book reservation system
*  Reservation expiration handling
*  Automatic late-return penalty calculation
*  Membership levels based on reading history
*  Persistent data storage using JSON
*  Borrowing and transaction history

## 🧠 OOP Concepts

This project was designed to practice and demonstrate core Python OOP concepts:

* **Encapsulation**
* **Inheritance**
* **Polymorphism**
* **Abstraction**
* Classes & Objects
* Properties
* Static Methods
* Magic Methods
* Enums

### Class Structure

```text
User
├── Staff
│   ├── Manager
│   └── Librarian
│
└── Guesst (Member)

Book
Transaction
Reservation

BookManager
UserManager
```

## 🏆 Membership System

Members automatically progress based on the number of books they have read:

| Level       | Books Read | Borrow Limit |
| ----------- | ---------: | -----------: |
| 🥉 Bronze   |        0–4 |            3 |
| 🥈 Silver   |        5–9 |            3 |
| 🥇 Gold     |      10–19 |            4 |
| 💎 Platinum |        20+ |            5 |

## 💰 Late Return Penalty

The system calculates penalties automatically:

```text
Penalty = Late Days × 2000 Toman
```

For example:

```text
3 days late → 3 × 2000 = 6000 Toman
```

## 🛠️ Technologies

* 🐍 Python 3
* 📦 JSON
* `datetime`
* `enum`
* File Handling

No external libraries are required.

## 📂 Project Structure

```text
library-system-management-in-python/
│
├── main.py
├── book.py
├── bookManager.py
├── user.py
├── userManager.py
├── Guesst.py
├── sttaf.py
├── Manager.py
├── Librarian.py
├── reservation.py
├── Transaction.py
├── enums.py
│
├── books.json
├── users.json
├── transactions.json
└── .gitignore
```

## 🚀 Getting Started

Clone the repository:

```bash
git clone git@github.com:ZeinabKazemi2006/library-system-management-in-python.git
```

Move into the project directory:

```bash
cd library-system-management-in-python
```

Run the application:

```bash
python main.py
```

## 🔮 Future Improvements

- [ ] Replace JSON storage with a relational database
- [ ] Add unit tests
- [ ] Add password hashing and improved authentication
- [ ] Build a graphical interface
- [ ] Develop a REST API

## 👩‍💻 Author

**Zeinab Kazemi**

Python Developer | OOP Enthusiast

---

⭐ If you find this project interesting, feel free to star the repository!
