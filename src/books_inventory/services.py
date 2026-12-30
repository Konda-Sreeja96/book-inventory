def list_books(books, genre=None, in_stock_only=False, skip=0, limit=5):
    result = []

    for book in books:
        if genre is not None and book["genre"] != genre:
            continue

        if in_stock_only and not book["in_stock"]:
            continue

        result.append(book)

    return result[skip:skip + limit]


def get_book(books, book_id):
    for book in books:
        if book["id"] == book_id:
            return book

    return None


def search_books(books, query):
    result = []

    for book in books:
        if query.lower() in book["title"].lower():
            result.append(book)

    return result


def add_book(books, new_book):
    books.append(new_book)


def final_price(book):
    price = book["price"]
    discount = book["discount"]

    if discount is None:
        return price

    return price - (price * discount / 100)


def price_stats(books):
    prices = [book["price"] for book in books]

    return {
        "minimum": min(prices),
        "maximum": max(prices),
        "average": sum(prices) / len(prices)
    }


def group_by_genre(books):
    groups = {}

    for book in books:
        genre = book["genre"]

        if genre not in groups:
            groups[genre] = []

        groups[genre].append(book)

    return groups


def unique_genres(books):
    return sorted(set(book["genre"] for book in books))