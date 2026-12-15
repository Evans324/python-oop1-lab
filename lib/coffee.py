class Coffee:
    """A coffee sold by the store."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self.size = size  # runs through the setter below
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        # Only accept Small, Medium, or Large
        if size in Coffee.VALID_SIZES:
            self._size = size
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        # Note the curly apostrophe in "here’s": the test expects it
        print("This coffee is great, here’s a tip!")
        self.price += 1