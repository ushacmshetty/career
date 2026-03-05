from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------- Normalization ----------------
def normalize_time(value):
    return {"less": 0.2, "medium": 0.6, "high": 1.0}[value]

def normalize_finance(value):
    return {"low": 0.4, "medium": 0.7, "high": 1.0}[value]

def normalize_consistency(value):
    return {"low": 0.3, "medium": 0.6, "high": 1.0}[value]

def normalize_skill(value):
    return {"beginner": 0.4, "intermediate": 0.7, "advanced": 1.0}[value]


# ---------------- Decision Logic ----------------
def calculate_score(data):
    weights = {
        "time": 25,
        "finance": 20,
        "consistency": 25,
        "skill": 20,
        "constraint": 10
    }

    score = (
        data["time"] * weights["time"] +
        data["finance"] * weights["finance"] +
        data["consistency"] * weights["consistency"] +
        data["skill"] * weights["skill"]
    )

    if data["constraint"] != "":
        score -= weights["constraint"]

    return round(score, 2)


def classify(score):
    if score >= 70:
        return "Feasible"
    elif score >= 50:
        return "Moderate Risk"
    else:
        return "Not Feasible"


# ---------------- Routes ----------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = {
        "time": normalize_time(request.form["time"]),
        "finance": normalize_finance(request.form["finance"]),
        "consistency": normalize_consistency(request.form["consistency"]),
        "skill": normalize_skill(request.form["skill"]),
        "constraint": request.form["constraint"]
    }

    score = calculate_score(data)
    status = classify(score)

    return render_template("result.html", score=score, status=status)


if __name__ == "__main__":
    app.run(debug=True)
