
from room import Room
from customer import customer as Customer
from booking import Booking
from billing import billing as Billing
from services import Services


class Hotel:

    def __init__(self):
        self.rooms = []
        self.customers = []
        self.bookings = []

        self.next_customer_id = 101
        self.next_booking_id = 1001

        self.billing = Billing()
        self.services = Services()

    # 1. ADD NEW ROOM
    def add_room(self, number, category, price):

        for room in self.rooms:
            if room.room_number == number:
                print("Room number already exists.")
                return

        if category not in ["Standard", "Deluxe", "Premium", "Suite"]:
            print("Invalid room category.")
            return

        if price <= 0:
            print("Price must be greater than zero.")
            return

        room = Room(number, category, price)
        self.rooms.append(room)

        print("Room added successfully.")

    # 2. VIEW ALL ROOMS
    def view_rooms(self):

        if len(self.rooms) == 0:
            print("No rooms available.")
            return

        for room in self.rooms:
            room.display_room()

    # 3. SEARCH ROOM
    def search_room(self, number):

        for room in self.rooms:
            if room.room_number == number:
                room.display_room()
                return room

        print("Room not found.")
        return None

    # 4. REGISTER CUSTOMER
    def register_customer(self, name, mobile, email):

        new_customer = Customer(
            self.next_customer_id, name, mobile, email
        )

        self.customers.append(new_customer)
        self.next_customer_id += 1

        print("Customer registered successfully.")
        print("Customer ID:", new_customer.customer_id)

    # 5. VIEW ALL CUSTOMERS
    def view_customers(self):

        if len(self.customers) == 0:
            print("No customers registered.")
            return

        for customer in self.customers:
            customer.display_customer()

    # FIND CUSTOMER
    def find_customer(self, customer_id):

        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer

        return None

    # FIND BOOKING
    def find_booking(self, booking_id):

        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking

        return None

    # 6. BOOK ROOM
    def book_room(self, customer_id, room_number, nights):

        customer = self.find_customer(customer_id)
        room = self.search_room(room_number)

        if customer is None:
            print("Customer not found.")
            return

        if room is None:
            return

        if nights <= 0:
            print("Nights must be greater than zero.")
            return

        if room.book_room():

            booking = Booking(
                self.next_booking_id,
                customer,
                room,
                nights
            )

            self.bookings.append(booking)

            print("Room booked successfully!")
            print("Booking ID:", self.next_booking_id)

            self.next_booking_id += 1

        else:
            print("Room is not available.")

    # 7. VIEW ALL BOOKINGS
    def view_bookings(self):

        if len(self.bookings) == 0:
            print("No bookings found.")
            return

        for booking in self.bookings:
            booking.display_booking()

    # 8. CUSTOMER CHECK-IN
    def check_in_customer(self, booking_id):

        booking = self.find_booking(booking_id)

        if booking is None:
            print("Booking not found.")
            return

        booking.check_in()

    # 9. CUSTOMER CHECK-OUT
    def check_out_customer(self, booking_id):

        booking = self.find_booking(booking_id)

        if booking is None:
            print("Booking not found.")
            return

        if booking.check_out():
            self.billing.generate_bill(booking)

    # 10. CANCEL BOOKING
    def cancel_booking(self, booking_id):

        booking = self.find_booking(booking_id)

        if booking is None:
            print("Booking not found.")
            return

        if booking.status != "Booked":
            print("Only bookings not yet checked in can be cancelled.")
            return

        booking.room.status = "Available"
        booking.status = "Cancelled"

        print("Booking cancelled successfully.")

    # 11. ADD FOOD CHARGES
    def add_food(self, booking_id, amount):

        booking = self.find_booking(booking_id)

        if booking is None:
            print("Booking not found.")
            return

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        self.services.add_food_service(booking, amount)

    # 12. ADD LAUNDRY CHARGES
    def add_laundry(self, booking_id, amount):

        booking = self.find_booking(booking_id)

        if booking is None:
            print("Booking not found.")
            return

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        self.services.add_laundry_service(booking, amount)

    # 13. CUSTOMER BOOKING HISTORY
    def show_customer_bookings(self, customer_id):

        customer = self.find_customer(customer_id)

        if customer is None:
            print("Customer not found.")
            return

        found = False

        for booking in self.bookings:

            if booking.customer.customer_id == customer_id:
                booking.display_booking()
                found = True

        if not found:
            print("No booking history found.")

    # 14. HOTEL DASHBOARD
    def show_dashboard(self):

        available = 0
        booked = 0
        occupied = 0
        maintenance = 0
        revenue = 0
        active_customers = 0

        for room in self.rooms:

            if room.status == "Available":
                available += 1

            elif room.status == "Booked":
                booked += 1

            elif room.status == "Occupied":
                occupied += 1

            elif room.status == "Maintenance":
                maintenance += 1

        for booking in self.bookings:

            if booking.status == "Checked In":
                active_customers += 1

            if booking.status == "Checked Out":
                revenue += booking.final_bill

        print("\n======= HOTEL DASHBOARD =======")
        print("Total Rooms       :", len(self.rooms))
        print("Available Rooms   :", available)
        print("Booked Rooms      :", booked)
        print("Occupied Rooms    :", occupied)
        print("Maintenance Rooms :", maintenance)
        print("Total Customers   :", len(self.customers))
        print("Active Stays      :", active_customers)
        print("Total Revenue     : Rs.", round(revenue, 2))
        print("================================")
