from sqlalchemy import select, func, desc

from connect import SessionLocal
from models import Student, Grade, Subject, Group, Teacher


def select_1():
    with SessionLocal() as session:
        result = session.execute(
            select(
                Student.id,
                Student.first_name,
                Student.last_name,
                func.round(func.avg(Grade.value), 2).label("avg_grade"),
            )
            .join(Grade)
            .group_by(Student.id)
            .order_by(desc("avg_grade"))
            .limit(5)
        ).all()

        return result


def select_2(subject_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Student.id,
                Student.first_name,
                Student.last_name,
                Subject.name,
                func.round(func.avg(Grade.value), 2).label("avg_grade"),
            )
            .join(Grade, Student.id == Grade.student_id)
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Subject.id == subject_id)
            .group_by(Student.id, Subject.name)
            .order_by(desc("avg_grade"))
            .limit(1)
        ).first()

        return result


def select_3(subject_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Group.id,
                Group.name,
                Subject.name,
                func.round(func.avg(Grade.value), 2).label("avg_grade"),
            )
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Subject.id == subject_id)
            .group_by(Group.id, Group.name, Subject.name)
            .order_by(Group.id)
        ).all()

        return result


def select_4():
    with SessionLocal() as session:
        result = session.execute(
            select(func.round(func.avg(Grade.value), 2).label("average_grade"))
        ).first()

        return result


def select_5(teacher_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Teacher.id,
                Teacher.first_name,
                Teacher.last_name,
                Subject.name,
            )
            .join(Subject, Subject.teacher_id == Teacher.id)
            .where(Teacher.id == teacher_id)
        ).all()

        return result


def select_6(group_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Group.id,
                Group.name,
                Student.id,
                Student.first_name,
                Student.last_name,
            )
            .join(Student, Student.group_id == Group.id)
            .where(Group.id == group_id)
            .order_by(Student.last_name)
        ).all()

        return result


def select_7(group_id: int, subject_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Group.name,
                Student.id,
                Student.first_name,
                Student.last_name,
                Subject.name,
                Grade.value,
                Grade.grade_date,
            )
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Group.id == group_id)
            .where(Subject.id == subject_id)
            .order_by(Student.last_name, Grade.grade_date)
        ).all()

        return result


def select_8(teacher_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Teacher.id,
                Teacher.first_name,
                Teacher.last_name,
                func.round(func.avg(Grade.value), 2).label("avg_grade"),
            )
            .join(Subject, Subject.teacher_id == Teacher.id)
            .join(Grade, Grade.subject_id == Subject.id)
            .where(Teacher.id == teacher_id)
            .group_by(Teacher.id)
        ).first()

        return result


def select_9(student_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Student.id,
                Student.first_name,
                Student.last_name,
                Subject.id,
                Subject.name,
            )
            .join(Grade, Grade.student_id == Student.id)
            .join(Subject, Subject.id == Grade.subject_id)
            .where(Student.id == student_id)
            .distinct()
            .order_by(Subject.name)
        ).all()

        return result


def select_10(student_id: int, teacher_id: int):
    with SessionLocal() as session:
        result = session.execute(
            select(
                Student.first_name,
                Student.last_name,
                Teacher.first_name,
                Teacher.last_name,
                Subject.name,
            )
            .join(Grade, Grade.student_id == Student.id)
            .join(Subject, Subject.id == Grade.subject_id)
            .join(Teacher, Teacher.id == Subject.teacher_id)
            .where(Student.id == student_id)
            .where(Teacher.id == teacher_id)
            .distinct()
            .order_by(Subject.name)
        ).all()

        return result


if __name__ == "__main__":
    # print(select_1())
    # print(select_2(1))
    # print(select_3(1))
    # print(select_4())
    # print(select_5(1))
    # print(select_6(1))
    # print(select_7(1, 1))
    # print(select_8(1))
    # print(select_9(1))
    print(select_10(1, 1))
