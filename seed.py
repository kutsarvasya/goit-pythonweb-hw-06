from random import randint, choice
from datetime import date, timedelta

from faker import Faker

from connect import SessionLocal
from models import Group, Teacher, Subject, Student, Grade


fake = Faker()


def seed_groups(session):
    groups = [Group(name=f"Group {i}") for i in range(1, 4)]
    session.add_all(groups)
    return groups


def seed_teachers(session):
    teachers = []
    for _ in range(5):
        teacher = Teacher(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
        )
        teachers.append(teacher)

    session.add_all(teachers)
    return teachers


def seed_subjects(session, teachers):
    subject_names = [
        "Math",
        "Physics",
        "Biology",
        "History",
        "English",
        "Chemistry",
    ]

    subjects = []
    for name in subject_names:
        subject = Subject(
            name=name,
            teacher=choice(teachers),
        )
        subjects.append(subject)

    session.add_all(subjects)
    return subjects


def seed_students(session, groups):
    students = []
    for _ in range(40):
        student = Student(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            group=choice(groups),
        )
        students.append(student)

    session.add_all(students)
    return students


def seed_grades(session, students, subjects):
    grades = []

    for student in students:
        for subject in subjects:
            for _ in range(randint(5, 15)):
                grade = Grade(
                    student=student,
                    subject=subject,
                    value=randint(1, 100),
                    grade_date=fake.date_between(start_date="-1y", end_date="today"),
                )
                grades.append(grade)

    session.add_all(grades)


def main():
    with SessionLocal() as session:
        try:
            groups = seed_groups(session)
            teachers = seed_teachers(session)
            subjects = seed_subjects(session, teachers)
            students = seed_students(session, groups)
            seed_grades(session, students, subjects)

            session.commit()
            print("Database seeded successfully ")

        except Exception as e:
            session.rollback()
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
