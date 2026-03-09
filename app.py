from flask import Flask, request, jsonify

app = Flask(__name__)

students = []

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    if not data or 'name' not in data or 'grade' not in data:
        return jsonify({"error": "Invalid input"}), 400

    student = {
        "id": len(students) + 1,
        "name": data["name"],
        "grade": data["grade"]
    }

    students.append(student)
    return jsonify(student), 201

@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    for student in students:
        if student["id"] == id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404
    @app.route("/students/search")
def search_students():
    query = request.args.get("name", "")
    results = [s for s in students if query.lower() in s["name"].lower()]
    return jsonify(results), 200

if __name__ == '__main__':
    app.run(debug=True)
