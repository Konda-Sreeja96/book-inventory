import json


def save_books(books, filename="books.json"):
    try:
        with open(filename, "w") as file:
            json.dump(books, file, indent=4)

        print("Books saved successfully!")

    except Exception as e:
        print("Error saving books:", e)


def load_books(filename="books.json"):
    try:
        with open(filename, "r") as file:
            books = json.load(file)

        return books

    except FileNotFoundError:
        print("File not found. Starting with empty inventory.")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return []