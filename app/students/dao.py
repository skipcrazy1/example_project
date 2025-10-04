from sqlalchemy import update, delete, event
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.future import select
from sqlalchemy.orm import joinedload
from app.dao.base import BaseDAO
from app.db import async_session_maker
from sqlalchemy import select
from app.students.model import Student
from app.majors.model import Major


class StudentDAO(BaseDAO):
    model = Student

    @classmethod
    async def find_full_data(cls, student_id: int):
        async with async_session_maker() as session:
            # Первый запрос для получения информации о студенте
            query = select(cls.model).options(joinedload(cls.model.major)).filter_by(id=student_id)
            result = await session.execute(query)
            student_info = result.scalar_one_or_none()

            # Если студент не найден, возвращаем None
            if not student_info:
                return None

            student_data = student_info.to_dict()
            student_data['major'] = student_info.major_name

            return student_data
        

@event.listens_for(Student, 'after_insert')        
def receive_after_insert(mapper, connection, targer):
    major_id = targer.major_id
    connection.execute(
        update(Major)
        .where(Major.id == major_id)
        .values(count_students=Major.count_students+1)
    )

@classmethod
async def add_student(cls, **student_data: dict):
    async with async_session_maker() as session:
        async with session.begin():
            new_student = Student(**student_data)
            session.add(new_student)
            await session.flush()
            new_student_id = new_student.id
            await session.commit()
            return new_student_id


@event.listens_for(Student, 'after_delete')
def receive_after_delete(mapper, connection, target):
    major_id = target.major_id
    connection.execute(
        update(Major)
        .where(Major.id == major_id)
        .values(count_students=Major.count_students-1)
    )

@classmethod
async def delete_student_by_id(cls, student_id: int):
    async with async_session_maker() as session:
        async with session.begin():
            query = select(cls.model).filter_by(id=student_id)
            result = await session.execute(query)
            student_to_delete = result.scalars_one_or_none()

            if not student_to_delete:
                return None
            
            #Удаление студента
            await session.execute(
                delete(cls.model).filter_by(id=student_id)
            )

            await session.commit()
            return student_id

# @classmethod 
# async def add_students(cls, student_data: dict):
#     async with async_session_maker() as session:
#         async with session.begin():
#             #Вставка нового студента
#             stmt = insert(cls.model).values(**student_data).returning(cls.model.id, cls.model.major_id)
#             result = await session.execute(stmt)
#             new_student_id, major_id = result.fetchone()

#             #Увеличение счетчика студентов в таблице Major
#             update_major = (
#                 update(Major)
#                 .where(Major.id == major_id)
#                 .values(count_students=Major.count_students+1)
#             )
#             await session.execute(update_major)

#             try:
#                 await session.commit()
#             except SQLAlchemyError as e:
#                 await session.rollback()
#                 raise e
#             return new_student_id