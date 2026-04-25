import argparse
from connect import SessionLocal
from create_item import create_item
from list_item import list_item
from models_map import MODELS
from remove_item import remove_item
from update_item import update_item


def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-a", "--action", required=True)
    parser.add_argument("-m", "--model", required=True)
    parser.add_argument("-i", "--id", type=int)
    parser.add_argument("-n", "--name")
    parser.add_argument("--first-name")
    parser.add_argument("--last-name")
    parser.add_argument("--group-id", type=int)
    parser.add_argument("--teacher-id", type=int)
    parser.add_argument("--student-id", type=int)
    parser.add_argument("--subject-id", type=int)
    parser.add_argument("--value", type=int)
    parser.add_argument("--date")

    return parser.parse_args()


def main():
    args = get_args()

    with SessionLocal() as session:
        try:
            if args.action == "create":
                create_item(session, args)
            elif args.action == "list":
                list_item(session, args)
            elif args.action == "update":
                update_item(session, args)
            elif args.action == "remove":
                remove_item(session, args)
            else:
                print("Unknown action")

        except Exception as e:
            session.rollback()
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
