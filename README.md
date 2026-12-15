# Object Oriented Programming Lab - Bookstore

A small Python project that models items sold in a bookstore using classes: a `Book` and a `Coffee`.

![Tests passing](screenshot.png)

## Features

### Book
- Attributes: `title`, `page_count`
- `page_count` must be an integer; otherwise it prints `page_count must be an integer`
- `turn_page()` prints a message about flipping the page

### Coffee
- Attributes: `size`, `price`
- `size` must be Small, Medium, or Large; otherwise it prints `size must be Small, Medium, or Large`
- `tip()` prints a thank-you message and increases the price by 1

## Installation

```bash
git clone https://github.com/Evans324/python-oop1-lab.git
cd python-oop1-lab
pipenv install
pipenv shell
```

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()

coffee = Coffee("Large", 3.50)
coffee.tip()
print(coffee.price)  # 4.5
```

## Running the tests

```bash
pytest
```

## Author

Evans