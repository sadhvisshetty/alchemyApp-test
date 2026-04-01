from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from loan_processing_logic import LoanBusinessLogicController
from datetime import datetime

app = Flask(__name__)
CORS(app)

loan_controller = LoanBusinessLogicController()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_loan', methods=['POST'])
def process_loan():
    try:
        data = request.json
        loan_application = _build_loan_application(data)
        result = loan_controller.process_loan_application(loan_application)
        return jsonify(result)
    except Exception as e:
        return jsonify(_build_error_response(e)), 400

def _build_loan_application(data: dict) -> dict:
    return {
        'name': data['name'],
        'gender': data['gender'],
        'dob': datetime.strptime(data['dob'], '%Y-%m-%d').date(),
        'monthly_income': data['income'] / 12,
        'requested_loan_amount': data['loanAmount'],
        'loan_tenure': 240
    }

def _build_error_response(error: Exception) -> dict:
    return {
        'approval_status': False,
        'message': f'Error processing application: {str(error)}',
        'emi': 0
    }

if __name__ == '__main__':
    app.run(debug=True)