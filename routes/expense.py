from flask import Blueprint, request, jsonify
from models import db, Expense

expense_bp = Blueprint('expense', __name__)


# ─────────────────────────────────────────────
# 1. Add a new expense
# POST /api/expenses
# Body: { "title": "Lunch", "amount": 150, "category": "food", "note": "optional" }
# ─────────────────────────────────────────────
@expense_bp.route('/expenses', methods=['POST'])
def add_expense():
    data = request.get_json()

    if not data or not data.get('title') or not data.get('amount') or not data.get('category'):
        return jsonify({"error": "title, amount, and category are required"}), 400

    expense = Expense(
        title    = data['title'],
        amount   = data['amount'],
        category = data['category'].lower(),
        note     = data.get('note', '')
    )
    db.session.add(expense)
    db.session.commit()
    return jsonify({"message": "Expense added successfully", "expense": expense.to_dict()}), 201


# ─────────────────────────────────────────────
# 2. Get all expenses
# GET /api/expenses
# ─────────────────────────────────────────────
@expense_bp.route('/expenses', methods=['GET'])
def get_all_expenses():
    expenses = Expense.query.order_by(Expense.date.desc()).all()
    return jsonify({
        "total_count": len(expenses),
        "expenses": [e.to_dict() for e in expenses]
    }), 200


# ─────────────────────────────────────────────
# 3. Get expenses by category
# GET /api/expenses/category/food
# ─────────────────────────────────────────────
@expense_bp.route('/expenses/category/<string:category>', methods=['GET'])
def get_by_category(category):
    expenses = Expense.query.filter_by(category=category.lower()).all()
    total = sum(e.amount for e in expenses)
    return jsonify({
        "category": category,
        "total_spent": total,
        "expenses": [e.to_dict() for e in expenses]
    }), 200


# ─────────────────────────────────────────────
# 4. Monthly report
# GET /api/expenses/report/2025/7
# ─────────────────────────────────────────────
@expense_bp.route('/expenses/report/<int:year>/<int:month>', methods=['GET'])
def monthly_report(year, month):
    expenses = Expense.query.filter(
        db.extract('year',  Expense.date) == year,
        db.extract('month', Expense.date) == month
    ).all()

    total = sum(e.amount for e in expenses)

    # Category-wise breakdown
    breakdown = {}
    for e in expenses:
        breakdown[e.category] = breakdown.get(e.category, 0) + e.amount

    return jsonify({
        "year":      year,
        "month":     month,
        "total":     total,
        "breakdown": breakdown,
        "expenses":  [e.to_dict() for e in expenses]
    }), 200


# ─────────────────────────────────────────────
# 5. Filter by date range
# GET /api/expenses/filter?start=2025-07-01&end=2025-07-31
# ─────────────────────────────────────────────
@expense_bp.route('/expenses/filter', methods=['GET'])
def filter_by_date():
    start = request.args.get('start')
    end   = request.args.get('end')

    if not start or not end:
        return jsonify({"error": "Provide both start and end query params (YYYY-MM-DD)"}), 400

    expenses = Expense.query.filter(Expense.date.between(start, end)).all()
    total    = sum(e.amount for e in expenses)
    return jsonify({
        "start":   start,
        "end":     end,
        "total":   total,
        "expenses": [e.to_dict() for e in expenses]
    }), 200


# ─────────────────────────────────────────────
# 6. Update an expense
# PUT /api/expenses/<id>
# ─────────────────────────────────────────────
@expense_bp.route('/expenses/<int:id>', methods=['PUT'])
def update_expense(id):
    expense = Expense.query.get_or_404(id)
    data    = request.get_json()

    expense.title    = data.get('title',    expense.title)
    expense.amount   = data.get('amount',   expense.amount)
    expense.category = data.get('category', expense.category)
    expense.note     = data.get('note',     expense.note)

    db.session.commit()
    return jsonify({"message": "Expense updated", "expense": expense.to_dict()}), 200


# ─────────────────────────────────────────────
# 7. Delete an expense
# DELETE /api/expenses/<id>
# ─────────────────────────────────────────────
@expense_bp.route('/expenses/<int:id>', methods=['DELETE'])
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    db.session.delete(expense)
    db.session.commit()
    return jsonify({"message": f"Expense '{expense.title}' deleted successfully"}), 200
