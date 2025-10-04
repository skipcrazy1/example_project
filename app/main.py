from fastapi import FastAPI
from app.students.router import router as router_students
from app.majors.router import router as router_majors

app = FastAPI()

@app.get('/')
def home_page():
    return {"message": "привет хабр"}


app.include_router(router_students)
app.include_router(router_majors)



# from fastapi import *
# from app.utils import json_to_dict_list
# from app.students.model import Student, Major
# # from app.db import add_student, upd_student, del_student
# import os
# from typing import Optional, List


# path_to_json = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'students.json')
# app = FastAPI()


# class RBStudent:
#     def __init__(self, course: int, major: Optional[str] = None, enrollment_year: Optional[int] = 2018):
#         self.course: int = course
#         self.major: Optional[str] = major
#         self.enrollment_year: Optional[int] = enrollment_year


# @app.get('/')
# def home_page():
#     return {'message': 'Hello World!'}


# @app.get('/students')
# def get_all_students(course: Optional[int] = None):
#     students = json_to_dict_list(path_to_json)
#     if course is None:
#         return students
#     else:
#         returned_list = []
#         for student in students:
#             if student["course"] == course:
#                 returned_list.append(student)
#         return returned_list


# @app.get('/students/{course}')
# def get_all_students_course(request_body: RBStudent = Depends()) -> List[Student]:
#     students = json_to_dict_list(path_to_json)
#     filtered_students = []
#     for student in students:
#         if student["course"] == request_body.course:
#             filtered_students.append(student)

#     if request_body.major:
#         filtered_students = [student for student in filtered_students if
#                              student['major'].lower() == request_body.major.lower()]

#     if request_body.enrollment_year:
#         filtered_students = [student for student in filtered_students if
#                              student['enrollment_year'] == request_body.enrollment_year]

#     return filtered_students


# @app.get('/student_id/{student_id}')
# def get_student_by_id(student_id: Optional[int] = None):
#     students = json_to_dict_list(path_to_json)
#     if student_id is None:
#         return students
#     else:
#         filt_student = []
#         for student in students:
#             if student["student_id"] == student_id:
#                 filt_student.append(student)
#         return filt_student


# @app.get('/student', response_model=Student)
# def get_student_by_id_param(student_id: int):
#     students = json_to_dict_list(path_to_json)
#     for student in students:
#         if student["student_id"] == student_id:
#             return student
        


# #Добавление студента
# @app.post('/add_student')
# def add_student_handler(student: Student):
#     student_dict = student.dict()
#     check = add_student(student_dict)
#     if check:
#         return {"message": "Студент успешно добавлен!"}
#     else:
#         return {"message": "Ошибка при добавлении студента"}
    

# #Обновление данных студента
# @app.put('/update_student')
# def update_student_handler(filter_student: SUpdateFilter, new_data: StudentUpdate):
#     check = upd_student(filter_student.dict(), new_data.dict())
#     if check:
#         return {"message": "Данные студента успешно обновлены"}
#     else:
#         raise HTTPException(status_code=400, detail='Ошибка при обновлении данных')
    

# #Удаление студента
# @app.delete('/delete_student')
# def delete_student_handler(filter_student: SDeleteFilter):
#     check = del_student(filter_student.key, filter_student.value)
#     if check:
#         return {"message": "Студент успешно удален"}
#     else:
#         raise HTTPException(status_code=400, detail="Ошибка при удалении студента")