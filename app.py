
from flask import Flask, render_template, request
import csv
import os
from forecasting_engine import forecast_sales
import pandas as pd

# Flask app setup
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure upload folder exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part in the request", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    try:
        # Read CSV into DataFrame
        df = pd.read_csv(filepath)

        # Check necessary columns exist
        required_columns = {'Item', 'Category', 'Price', 'Units Sold', 'Date'}
        if not required_columns.issubset(set(df.columns)):
            return "Uploaded CSV is missing required columns", 400

        # Run ML-based forecasting
        forecasted_data = forecast_sales(df.to_dict(orient='records'))

        return render_template('result.html', data=forecasted_data)
    except Exception as e:
        return f"Error processing file: {e}", 500

# Start the server
if __name__ == '__main__':
    app.run(debug=True)
