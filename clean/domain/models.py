class CustomerEntity:
    def __init__(self, id, username, phone, dob):
        self.id = id
        self.username = username
        self.phone = phone
        self.dob = dob


class BookEntity:
    def __init__(self, id, title, author, price, stock):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.stock = stock


class CartItemEntity:
    def __init__(self, book_id, quantity):
        self.book_id = book_id
        self.quantity = quantity
