# Base Class
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_info(self):
        return f"Book: {self.title}, Author: {self.author}, Price: {self.price}"

# Derived Class (Inheritance Example)
class FoodBook(Book):
    def __init__(self, title, author, price, category):
        super().__init__(title, author, price)  # Inherit from Book
        self.category = category

    # Method overriding (Polymorphism)
    def get_info(self):
        return f"Food Book: {self.title}, Author: {self.author}, Category: {self.category}, Price: {self.price}"

# Creating Objects
book1 = Book("Basics of Food Engineering", "The-ice-Queen", 2000)
food_book1 = FoodBook("Healthy Eating", "Dimf-Kia Foods", 3500, "Nutrition")

print(book1.get_info())
print(food_book1.get_info())