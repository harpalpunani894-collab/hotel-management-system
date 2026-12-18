class Services:
    def add_food_services(self,booking,amount):
        booking.add_food(amount)

    def add_laundry_service(self,booking,amount):
        booking.add_laundry(amount)
        