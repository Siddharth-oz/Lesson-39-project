from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate_date_difference():
    days_difference = None
    date1_str = ""
    date2_str = ""
    error_message = None

    if request.method == 'POST':
        date1_str = request.form.get('date1')
        date2_str = request.form.get('date2')

        if date1_str and date2_str:
            try:
                date1 = datetime.strptime(date1_str, '%Y-%m-%d')
                date2 = datetime.strptime(date2_str, '%Y-%m-%d')
                
                days_difference = abs((date2 - date1).days)
            except ValueError:
                error_message = "Invalid date format received. Please try again."
        else:
            error_message = "Please select both dates."

    return render_template(
        'index.html', 
        days_difference=days_difference, 
        date1=date1_str, 
        date2=date2_str,
        error=error_message
    )

if __name__ == '__main__':
    app.run(port=5000, debug=True)