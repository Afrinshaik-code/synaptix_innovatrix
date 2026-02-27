from flask import Flask, render_template, request

app = Flask(__name__)

skill_levels = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3
}

internship_requirements = {
    "Python": 40,
    "React": 30,
    "Communication": 30
}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/match', methods=["POST"])
def match():
    total_weight = sum(internship_requirements.values())
    total_score = 0
    explanation = []

    for skill, weight in internship_requirements.items():
        student_level = request.form.get(skill)
        level_score = skill_levels[student_level]

        skill_score = (level_score / 3) * weight
        total_score += skill_score

        explanation.append(
            f"{skill}: {student_level} → {round(skill_score,2)} points"
        )

    match_percentage = round((total_score / total_weight) * 100, 2)

    return render_template("result.html",
                           score=match_percentage,
                           explanation=explanation)

if __name__ == "__main__":
    app.run(debug=True)