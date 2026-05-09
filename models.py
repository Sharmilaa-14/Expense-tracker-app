from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Expense(db.Model):
    __tablename__ = 'expenses'

    id       = db.Column(db.Integer, primary_key=True)
    title    = db.Column(db.String(100), nullable=False)
    amount   = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)   # food, travel, bills, etc.
    note     = db.Column(db.String(255), nullable=True)
    date     = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id":       self.id,
            "title":    self.title,
            "amount":   self.amount,
            "category": self.category,
            "note":     self.note,
            "date":     self.date.strftime("%Y-%m-%d %H:%M:%S")
        }

    def __repr__(self):
        return f"<Expense {self.title} - ₹{self.amount}>"
