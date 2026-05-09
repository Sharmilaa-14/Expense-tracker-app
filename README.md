# 💸 Smart Expense Tracker API

A RESTful API built with **Flask**, **SQLAlchemy**, and **MySQL** to manage personal expenses with category filtering, monthly reports, and date-range queries.

---

## 🚀 Setup Instructions

### 1. Clone & navigate
```bash
cd expense_tracker
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create MySQL database
```sql
CREATE DATABASE expense_db;
```

### 5. Configure environment
Create a `.env` file:
```
DATABASE_URL=mysql+mysqlconnector://root:yourpassword@localhost/expense_db
SECRET_KEY=your-secret-key
```

### 6. Run migrations
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 7. Run the app
```bash
python app.py
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/expenses` | Add new expense |
| GET | `/api/expenses` | Get all expenses |
| GET | `/api/expenses/category/<name>` | Get by category |
| GET | `/api/expenses/report/<year>/<month>` | Monthly report |
| GET | `/api/expenses/filter?start=&end=` | Filter by date range |
| PUT | `/api/expenses/<id>` | Update expense |
| DELETE | `/api/expenses/<id>` | Delete expense |

---

## 📝 Sample Request

### Add Expense
```json
POST /api/expenses
{
  "title": "Lunch",
  "amount": 150,
  "category": "food",
  "note": "Rice and curry"
}
```

### Monthly Report
```
GET /api/expenses/report/2025/7
```

### Filter by Date Range
```
GET /api/expenses/filter?start=2025-07-01&end=2025-07-31
```

---

## 🛠️ Tech Stack
- **Backend**: Flask, Flask-SQLAlchemy, Flask-Migrate
- **Database**: MySQL
- **ORM**: SQLAlchemy
- **Tools**: Git, VS Code, Postman
