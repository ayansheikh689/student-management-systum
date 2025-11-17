from database import conn, cursor

# 1️⃣ Add Student
# crud.py
def add_student_db(name, age, course):  # name change
    cursor.execute(
        "INSERT INTO students (name, age, course) VALUES (?, ?, ?)", 
        (name, age, course)
    )
    conn.commit()
    return {"message": "Student added successfully"}



# 2️⃣ Get All Students
def get_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    # List of dicts bana dete hain
    return [{"id": s[0], "name": s[1], "age": s[2], "course": s[3]} for s in students]

# 3️⃣ Get Single Student by ID
def get_student(student_id):
    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    s = cursor.fetchone()
    if s:
        return {"id": s[0], "name": s[1], "age": s[2], "course": s[3]}
    else:
        return None

# 4️⃣ Update Student
def update_student(student_id, name=None, age=None, course=None):
    student = get_student(student_id)
    if not student:
        return {"error": "Student not found"}

    # Agar koi value pass nahi hui to purani value use karo
    name = name if name is not None else student["name"]
    age = age if age is not None else student["age"]
    course = course if course is not None else student["course"]

    cursor.execute(
        "UPDATE students SET name=?, age=?, course=? WHERE id=?",
        (name, age, course, student_id)
    )
    conn.commit()
    return {"message": "Student updated successfully"}

# 5️⃣ Delete Student
def delete_student(student_id):
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    return {"message": "Student deleted successfully"}
