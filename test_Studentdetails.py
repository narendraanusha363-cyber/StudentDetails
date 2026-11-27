from Student_details import get_student_details

def test_student_name():
    student = get_student_details("Anusha", "01", "KLE", "Hubli")
    assert student["name"] == "Anusha"

def test_student_usn():
    student = get_student_details("Anusha", "01", "KLE", "Hubli")
    assert student["usn"] == "01"

def test_student_college():
    student = get_student_details("Anusha", "01", "KLE", "Hubli")
    assert student["college"] == "KLE"

def test_student_city():
    student = get_student_details("Anusha", "01", "KLE", "Hubli")
    assert student["city"] == "Hubli"