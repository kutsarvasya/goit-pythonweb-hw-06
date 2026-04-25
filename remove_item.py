from models_map import MODELS


def remove_item(session, args):
    if args.id is None:
        raise ValueError("id is required for remove")

    Model = MODELS.get(args.model)

    if Model is None:
        raise ValueError("Unknown model")

    item = session.get(Model, args.id)

    if item is None:
        raise ValueError(f"{args.model} with id={args.id} not found")

    session.delete(item)
    session.commit()

    print(f"{args.model} with id={args.id} removed")
