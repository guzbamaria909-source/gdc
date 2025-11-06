from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# Коллекция студентов в виде словаря
students = {
    1: {"id": 1, "fio": "Иванов Иван Иванович", "grade": 5},
    2: {"id": 2, "fio": "Петров Петр Петрович", "grade": 4},
    3: {"id": 3, "fio": "Сидорова Мария Сергеевна", "grade": 5},
    4: {"id": 4, "fio": "Кузнецов Алексей Викторович", "grade": 3},
    5: {"id": 5, "fio": "Николаева Екатерина Дмитриевна", "grade": 4}
}

next_id = 6

# Главная страница - список всех студентов
@app.route('/')
def index():
    return render_template('index.html', students=students.values())

# Показать информацию о конкретном студенте
@app.route('/students/<int:student_id>')
def get_student(student_id):
    student = students.get(student_id)
    if not student:
        return "Студент не найден", 404
    return render_template('student_detail.html', student=student)

# Показать форму для добавления студента
@app.route('/students/add')
def show_add_form():
    return render_template('add_student.html')

# Добавить нового студента (CREATE)
@app.route('/students', methods=['POST'])
def add_student():
    global next_id
    fio = request.form['fio']
    grade = int(request.form['grade'])
    
    new_student = {
        "id": next_id,
        "fio": fio,
        "grade": grade
    }
    
    students[next_id] = new_student
    next_id += 1
    
    return redirect(url_for('index'))

# Показать форму для редактирования студента
@app.route('/students/<int:student_id>/edit')
def show_edit_form(student_id):
    student = students.get(student_id)
    if not student:
        return "Студент не найден", 404
    return render_template('edit_student.html', student=student)

# Обновить данные студента (UPDATE)
@app.route('/students/<int:student_id>', methods=['POST'])
def update_student(student_id):
    if student_id not in students:
        return "Студент не найден", 404
    
    fio = request.form['fio']
    grade = int(request.form['grade'])
    
    students[student_id] = {
        "id": student_id,
        "fio": fio,
        "grade": grade
    }
    
    return redirect(url_for('index'))

# Удалить студента (DELETE)
@app.route('/students/<int:student_id>/delete')
def delete_student(student_id):
    if student_id in students:
        del students[student_id]
    return redirect(url_for('index'))

# REST API endpoints

# Получить всех студентов в формате JSON
@app.route('/api/students', methods=['GET'])
def api_get_students():
    return jsonify(list(students.values()))

# Получить конкретного студента по ID в формате JSON
@app.route('/api/students/<int:student_id>', methods=['GET'])
def api_get_student(student_id):
    student = students.get(student_id)
    if not student:
        return jsonify({"error": "Студент не найден"}), 404
    return jsonify(student)

# Добавить студента через API
@app.route('/api/students', methods=['POST'])
def api_add_student():
    global next_id
    data = request.get_json()
    
    if not data or 'fio' not in data or 'grade' not in data:
        return jsonify({"error": "Необходимы поля fio и grade"}), 400
    
    new_student = {
        "id": next_id,
        "fio": data['fio'],
        "grade": data['grade']
    }
    
    students[next_id] = new_student
    next_id += 1
    
    return jsonify(new_student), 201

# Обновить студента через API
@app.route('/api/students/<int:student_id>', methods=['PUT'])
def api_update_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Студент не найден"}), 404
    
    data = request.get_json()
    if not data or 'fio' not in data or 'grade' not in data:
        return jsonify({"error": "Необходимы поля fio и grade"}), 400
    
    students[student_id] = {
        "id": student_id,
        "fio": data['fio'],
        "grade": data['grade']
    }
    
    return jsonify(students[student_id])

# Удалить студента через API
@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def api_delete_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Студент не найден"}), 404
    
    deleted_student = students[student_id]
    del students[student_id]
    
    return jsonify(deleted_student)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
