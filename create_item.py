from datetime import datetime

from models import Teacher, Group, Student, Subject, Grade


def create_item(session, args):
    if args.model == "Teacher":
        first_name, last_name = args.name.split(maxsplit=1)
        item = Teacher(first_name=first_name, last_name=last_name)

    elif args.model == "Group":
        item = Group(name=args.name)
    elif args.model == "Student":
        if not args.first_name or not args.last_name or not args.group_id:
            raise ValueError("first_name, last_name and group_id are required")

        item = Student(
            first_name=args.first_name,
            last_name=args.last_name,
            group_id=args.group_id,
        )
    elif args.model == "Subject":
        if not args.name or args.teacher_id is None:
            raise ValueError("name and teacher_id are required")

        item = Subject(name=args.name, teacher_id=args.teacher_id)
    elif args.model == "Grade":
        if (
            args.student_id is None
            or args.subject_id is None
            or args.value is None
            or not args.date
        ):
            raise ValueError("student_id, subject_id, value and date are required")

        item = Grade(
            student_id=args.student_id,
            subject_id=args.subject_id,
            value=args.value,
            grade_date=datetime.strptime(args.date, "%Y-%m-%d").date(),
        )
    else:
        raise ValueError("Create for this model is not implemented yet")

    session.add(item)
    session.commit()
    print(f"{args.model} created")
