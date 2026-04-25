from datetime import datetime

from models_map import MODELS


def update_item(session, args):
    if args.id is None:
        raise ValueError("id is required for update")

    Model = MODELS.get(args.model)

    if Model is None:
        raise ValueError("Unknown model")

    item = session.get(Model, args.id)

    if item is None:
        raise ValueError(f"{args.model} with id={args.id} not found")

    if args.model == "Teacher":
        if args.name:
            first_name, last_name = args.name.split(maxsplit=1)
            item.first_name = first_name
            item.last_name = last_name

    elif args.model == "Group":
        item.name = args.name

    elif args.model == "Student":
        if args.first_name:
            item.first_name = args.first_name
        if args.last_name:
            item.last_name = args.last_name
        if args.group_id is not None:
            item.group_id = args.group_id

    elif args.model == "Subject":
        if args.name:
            item.name = args.name
        if args.teacher_id is not None:
            item.teacher_id = args.teacher_id

    elif args.model == "Grade":
        if args.student_id is not None:
            item.student_id = args.student_id
        if args.subject_id is not None:
            item.subject_id = args.subject_id
        if args.value is not None:
            item.value = args.value
        if args.date:
            item.grade_date = datetime.strptime(args.date, "%Y-%m-%d").date()

    session.commit()
    print(f"{args.model} updated")
