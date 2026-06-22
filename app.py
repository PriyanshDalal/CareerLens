from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load ML Model
model = joblib.load("model/placement_model.pkl")


# =========================
# HOME PAGE
# =========================

@app.route('/')
def home():
    return render_template(
        'index.html',
        result=None,
        probability=None,
        recommendation=None,
        cgpa=0,
        projects=0,
        internships=0,
        coding=0,
        communication=0,
        aptitude=0
    )


# =========================
# PLACEMENT PREDICTION
# =========================

@app.route('/predict', methods=['POST'])
def predict():

    cgpa = float(request.form['cgpa'])
    projects = int(request.form['projects'])
    internships = int(request.form['internships'])
    coding = int(request.form['coding'])
    communication = int(request.form['communication'])
    aptitude = int(request.form['aptitude'])

    data = [[
        cgpa,
        projects,
        internships,
        coding,
        communication,
        aptitude
    ]]

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0]

    placement_probability = round(
        probability[1] * 100,
        2
    )

    if int(prediction) == 1:

        result = "Likely To Be Placed"

        recommendation = (
            "Strong placement chances. "
            "Focus on DSA, projects and interview preparation."
        )

    else:

        result = "Placement Chances Low"

        recommendation = (
            "Improve CGPA, coding skills and "
            "complete more projects."
        )

    return render_template(
    'index.html',
    result=result,
    probability=placement_probability,
    recommendation=recommendation,

    cgpa=cgpa,
    projects=projects,
    internships=internships,
    coding=coding,
    communication=communication,
    aptitude=aptitude
)

# =========================
# SGPA CALCULATOR
# =========================

@app.route('/sgpa', methods=['GET', 'POST'])
def sgpa():

    sgpa_value = None
    total_credits = 0
    backlog = False

    if request.method == 'POST':

        subject_count = int(
            request.form['subject_count']
        )

        total_points = 0

        for i in range(1, subject_count + 1):

            marks = int(
                request.form[f'm{i}']
            )

            credits = int(
                request.form[f'c{i}']
            )

            # GGSIPU Grade Point Conversion

            if marks >= 90:
                grade_point = 10

            elif marks >= 75:
                grade_point = 9

            elif marks >= 65:
                grade_point = 8

            elif marks >= 55:
                grade_point = 7

            elif marks >= 50:
                grade_point = 6

            elif marks >= 45:
                grade_point = 5

            elif marks >= 40:
                grade_point = 4

            else:
                grade_point = 0
                backlog = True

            total_points += (
                credits * grade_point
            )

            total_credits += credits

        if total_credits > 0:

            sgpa_value = round(
                total_points / total_credits,
                2
            )

    return render_template(
        'sgpa.html',
        sgpa=sgpa_value,
        total_credits=total_credits,
        backlog=backlog
    )


# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)