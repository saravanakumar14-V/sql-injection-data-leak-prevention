# 🛡️ SQL Injection Data Leak Prevention System

A secure web application developed using **Flask** that detects and prevents **SQL Injection attacks**, protects sensitive user information through **AES-256 encryption**, secures authentication using **JWT** and **bcrypt**, and provides a modern **security monitoring dashboard**.

---

## 📖 Project Overview

SQL Injection remains one of the most common web application attacks, allowing attackers to manipulate database queries and potentially steal or modify sensitive information.

This project demonstrates how modern security techniques can be integrated into a web application to:

- Detect SQL Injection attacks
- Prevent malicious database requests
- Encrypt sensitive user information
- Secure authentication
- Monitor attacks through a real-time dashboard

---

# 🚀 Features

### 🔐 Authentication
- User Registration
- User Login
- JWT Authentication
- Password Hashing using bcrypt

### 🛡 Security
- SQL Injection Detection
- SQL Injection Prevention
- AES-256 Email Encryption
- Capability Code Generation
- Attack Logging

### 📊 Dashboard
- Security Dashboard
- Total Users
- Total SQL Injection Attempts
- Blocked Attacks
- Recent Attack Logs
- Latest Registered Users
- Analytics Page
- Security Settings Page

### 💾 Database
- SQLite Database
- SQLAlchemy ORM

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Flask | Web Framework |
| SQLite | Database |
| SQLAlchemy | ORM |
| Flask-JWT-Extended | Authentication |
| Flask-Bcrypt | Password Hashing |
| Cryptography (Fernet) | AES Encryption |
| Bootstrap 5 | UI Framework |
| HTML5 | Frontend |
| CSS3 | Styling |
| JavaScript | Frontend Logic |
| Chart.js | Dashboard Charts |

---

# 📂 Project Structure

```
sql-injection-data-leak-prevention/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── db.py
│   └── models.py
│
├── routes/
│   ├── auth.py
│   ├── user.py
│   └── admin.py
│
├── security/
│   ├── aes.py
│   ├── password_utils.py
│   ├── sql_detector.py
│   └── capability.py
│
├── services/
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│   ├── dashboard.html
│   ├── login.html
│   ├── register.html
│   ├── users.html
│   ├── attacks.html
│   ├── analytics.html
│   └── settings.html
│
└── tests/
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/sql-injection-data-leak-prevention.git
```

```
cd sql-injection-data-leak-prevention
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

Example:

```env
SECRET_KEY=your_secret_key

JWT_SECRET_KEY=your_jwt_secret

AES_KEY=your_generated_fernet_key
```

---

## Run Application

```bash
python app.py
```

Application starts at

```
http://127.0.0.1:5000
```

---

# 🧪 Testing

## Register User

```
POST /register
```

Example

```json
{
  "username":"john",
  "email":"john@gmail.com",
  "password":"password123"
}
```

---

## Login

```
POST /login
```

```json
{
  "username":"john",
  "password":"password123"
}
```

---

## SQL Injection Test

```json
{
  "username":"admin' OR 1=1 --",
  "password":"12345678"
}
```

Expected Result

```
SQL Injection Detected!
```

The attempt will automatically be logged in the dashboard.

---

# 📸 Screenshots

Add screenshots here:

- Login Page
- Register Page
- Dashboard
- Users Page
- Attack Logs
- Analytics
- Settings
- SQL Injection Detection
- SQLite Database

---

# 🔒 Security Features

- AES-256 Encryption
- JWT Authentication
- bcrypt Password Hashing
- SQL Injection Detection
- Attack Logging
- Capability Code Generation
- Secure User Authentication

---

# 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Secure Authentication
- Data Encryption
- SQL Injection Prevention
- Flask Web Development
- REST APIs
- Database Security
- Secure Coding Practices
- Cybersecurity Fundamentals

---

# 🔮 Future Enhancements

- Machine Learning-based Threat Detection
- Email Alert System
- Role-Based Access Control (RBAC)
- Multi-Factor Authentication (MFA)
- PostgreSQL/MySQL Support
- Docker Deployment
- Cloud Deployment
- Audit Reports
- Live Attack Monitoring
- Admin Management Panel

---

# 👨‍💻 Author

**Saravanakumar**

B.Tech Artificial Intelligence & Data Science

Anna University

---

# 📄 License

This project is developed for educational and academic purposes.
