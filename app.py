from flask import Flask, request, jsonify
import os

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return "Student API is Running!"

@app.route('/students', methods=['POST'])
def create_student():
    data = request.json
    students.append(data)
    return jsonify({"message": "Student added successfully"}), 201

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    if id < len(students):
        return jsonify(students[id])
    return jsonify({"error": "Student not found"}), 404

@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    if id < len(students):
        students[id] = request.json
        return jsonify({"message": "Student updated"}), 200
    return jsonify({"error": "Student not found"}), 404

@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    if id < len(students):
        students.pop(id)
        return jsonify({"message": "Student deleted"}), 200
    return jsonify({"error": "Student not found"}), 404

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)