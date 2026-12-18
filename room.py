class Room:
    def __init__(self,room_number,category,price):
        self.room_number = room_number
        self.category = category
        self.price = price
        self.status = "Available"

    def display_room(self):
        print("-------------------------------")
        print("Room Number  :",self.room_number)
        print("Category     :",self.category)
        print("Price        :Rs.",self.price)
        print("status       :",self.status)

    def book_room(self):
        if self.status == "Available":
            self.status = "Booked"
            return True
        return False

    def check_in(self):
        if self.status == "Booked":
            self.status = "Occupied"
            return True
        return False   

    def check_out(self):
        if self.status == "Occupied":
            self.status = "Available"
            return True
        return False
         