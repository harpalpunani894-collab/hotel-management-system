class Booking:
    def __init__(self,booking_id,customer,room,nights):
        self.booking_id = booking_id
        self.customer = customer
        self.room = room
        self.nights = nights
        self.food_charge = 0
        self.laundry_charge = 0
        self.status = "Booked"
        self.final_bill = 0

    def check_in(self):
        if self.status =="Booked":
            if self.room.check_in():
                self.status = "Checked In"
                print("Check-in successful!")
                return True
            
        print("Check-in not possible.")
        return False
    
    def check_out(self):
        if self.status == "Checked In":
            if self.room.check_out():
                self.status = "Checked Out"
                print("Check-out successful!")
                return True

            print("check-out not possible.")
            return False

    def add_food(self,amount):
        if self.status == "checked in" and amount >0:
            self.food_charge += amount
            print("Food charge added.")
        else:
            print("Invalid amount or booking is not checked in.")

    def add_laundry(self,amount):
        if self.status == "Checked In" and amount >0:
            self.laundry_charge += amount
            print("Laundry charge added.")
        else:
            print("Invalid amount or booking is not checked in.")

    def display_booking(self):
        print("-" * 40)
        print("Booking ID   :",self.booking_id)
        print("Customer     :",self.customer.name)
        print("Room         :",self.room.room_number)
        print("Nights       :",self.nights)
        print("Status       :",self.status)