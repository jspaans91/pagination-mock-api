from faker import Faker
from config import Config
import datetime

GENRES = [
    "Fiction", "Non-Fiction", "Science Fiction", "Fantasy", "Mystery",
    "Thriller", "Romance", "Horror", "Biography", "History",
    "Self-Help", "Science", "Philosophy", "Poetry", "Travel"
]

LANGUAGES = ["English", "Spanish", "French", "German", "Dutch", "Italian", "Portuguese"]


def generate_books(seed=Config.DATA_SEED, total=Config.TOTAL_BOOKS):
    fake = Faker()
    fake.seed_instance(seed)
    books = []
    for i in range(1, total + 1):
        books.append({
            "id": i,
            "title": fake.catch_phrase(),
            "author": fake.name(),
            "isbn": fake.isbn13(separator="-"),
            "genre": fake.random_element(GENRES),
            "year": fake.random_int(min=1950, max=datetime.date.today().year),
            "publisher": fake.company(),
            "language": fake.random_element(LANGUAGES),
            "pages": fake.random_int(min=80, max=1200),
            "rating": round(fake.random.uniform(1.0, 5.0), 1),
            "in_stock": fake.boolean(chance_of_getting_true=75),
            "price": round(fake.random.uniform(5.99, 49.99), 2),
            "description": fake.text(max_nb_chars=200),
            "created_at": fake.date_between(start_date="-5y", end_date="today").isoformat(),
        })
    return books


# Generate once at import - stable across all requests
BOOKS = generate_books()
