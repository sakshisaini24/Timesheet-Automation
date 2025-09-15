from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import generate_timesheet

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """Renders the main chatbot UI page."""
    return render_template('index.html')

@app.route('/generate_draft')
def generate_draft():
    """Endpoint to generate and return the timesheet draft as JSON."""
    try:
        draft = generate_timesheet.generate_timesheet_draft()
        return jsonify(draft)
    except Exception as e:
        print(f"Error generating draft: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/submit_timesheet', methods=['POST'])
def submit_timesheet():
    """Endpoint to receive confirmed data and submit to Salesforce."""
    try:
        data = request.json
        if not data:
            return jsonify({'status': 'error', 'message': 'No data received'}), 400
            
        result = generate_timesheet.submit_to_salesforce(data)
        
        print("Salesforce Submission Result:", result)
        
        return jsonify(result)
    except Exception as e:
        print(f"Error submitting timesheet: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500
    
if __name__ == '__main__':
    # Make sure to set your environment variables before running!
    # set SF_USERNAME=your_username
    # set SF_PASSWORD=your_api_password
    app.run(debug=True, port=5000)