class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price

    def info(self):
        print(f'китептин аты: {self.title}')
        print(f'Автору: {self.author}')
        print(f'китептин баасы: {self.price}')

book1 = Book('Ак-кеме', 'Чынгыз.A',500)
book1.info()