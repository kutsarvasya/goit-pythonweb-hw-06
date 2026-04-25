from sqlalchemy import select

from models_map import MODELS


def list_item(session, args):
    Model = MODELS.get(args.model)

    if Model is None:
        raise ValueError("Unknown model")

    items = session.execute(select(Model)).scalars().all()

    for item in items:
        print(item)
