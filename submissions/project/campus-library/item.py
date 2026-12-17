class Item:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} by {self.author}"

    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented

        return (
            self.__class__ == other.__class__
            and self.title == other.title
            and self.author == other.author
        )