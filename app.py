from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)

# 🧠 Dummy resume and job data
resumes = [
    {
        "id": 1,
        "name": "Alice Johnson",
        "skills": "Python, Machine Learning, Flask, SQL",
        "experience": 3
    },
    {
        "id": 2,
        "name": "Bob Smith",
        "skills": "React, JavaScript, HTML, CSS, Node.js",
        "experience": 2
    },
    {
        "id": 3,
        "name": "Charlie Lee",
        "skills": "Java, Spring Boot, REST APIs, MySQL",
        "experience": 4
    },
]

def score_resume(job_description, resume):
    """
    Basic scoring: count overlap of keywords between job description and resume.
    """
    job_words = set(job_description.lower().replace(",", "").split())
    resume_words = set(resume["skills"].lower().replace(",", "").split())

    # simple intersection ratio
    score = len(job_words.intersection(resume_words)) / max(len(job_words), 1)
    return round(score * 100, 2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rank', methods=['POST'])
def rank():
    data = request.get_json()
    job_description = data.get("job_description", "")

    results = []
    for r in resumes:
        score = score_resume(job_description, r)
        results.append({
            "name": r["name"],
            "skills": r["skills"],
            "experience": r["experience"],
            "match_score": score
        })

    # sort by highest match
    results = sorted(results, key=lambda x: x["match_score"], reverse=True)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
