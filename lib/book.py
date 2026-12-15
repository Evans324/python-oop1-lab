#!/usr/bin/env python3

class Book:
    """A book that can be read page by page."""

    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count  # runs through the setter below

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, page_count):
        # Only accept whole numbers
        if isinstance(page_count, int):
            self._page_count = page_count
        else:
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")
    
        