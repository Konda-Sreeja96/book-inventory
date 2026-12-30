from books_inventory.data import BOOKS
from books_inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    final_price,
    price_stats,
    group_by_genre,
    unique_genres
)
from books_inventory.errors import (
    InventoryError,
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)
from books_inventory.storage import save_books, load_books

from tabulate import tabulate


books = load_books() or BOOKS


def show_menu():
    print("\n=== Books Inventory ===")
    print("1. List books")
    print("2. Get book by ID")
    print("3. Search by title")
    print("4. Add a book")
    print("5. Price stats")
    print("6. Group by genre")
    print("7. Save to file")
    print("8. Exit")


def main():
    global books

    while True:
        show_menu()

        try:
            choice = int(input("Choose an option: "))

            if choice == 1:
                result = list_books(books)
                print(tabulate(result, headers="keys", tablefmt="grid"))

            elif choice == 2:
                book_id = int(input("Enter book ID: "))
                book = get_book(books, book_id)

                if book is None:
                    raise BookNotFoundError(
                        f"Book {book_id} not found."
                    )

                print(book)

            elif choice == 3:
                query = input("Enter title: ")

                if len(query) < 2:
                    raise ValueError("Search needs 2 characters.")

                result = search_books(books, query)
                print(tabulate(result, headers="keys", tablefmt="grid"))

            elif choice == 4:
                title = input("Title: ")
                author = input("Author: ")
                genre = input("Genre: ")
                price = float(input("Price: "))

                if price <= 0:
                    raise InvalidPriceError("Price must be greater than 0.")

                if any(
                    b["title"].lower() == title.lower()
                    and b["author"].lower() == author.lower()
                    for b in books
                ):
                    raise DuplicateBookError("Book already exists.")

                new_book = {
                    "id": max((b["id"] for b in books), default=0) + 1,
                    "title": title,
                    "author": author,
                    "genre": genre,
                    "price": price,
                    "year": None,
                    "in_stock": True,
                    "tags": [],
                    "publisher": {},
                    "discount": None
                }

                books.append(new_book)
                print("Book added successfully!")

            elif choice == 5:
                minimum, maximum, average = price_stats(books)
                print(tabulate(
                    [["Minimum", minimum],
                     ["Maximum", maximum],
                     ["Average", average]],
                    headers=["Statistic", "Price"],
                    tablefmt="grid"
                ))

            elif choice == 6:
                print(group_by_genre(books))

            elif choice == 7:
                save_books(books)
                print("Books saved!")

            elif choice == 8:
                print("Session ended.")
                break

            else:
                print("Please choose between 1 and 8.")

        except ValueError:
            print("Please enter a valid number.")

        except InventoryError as e:
            print("Error:", e)

        except Exception as e:
            print("Something went wrong:", e)


if __name__ == "__main__":
    main()