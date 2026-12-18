
from Hotel import Hotel

hotel = Hotel()

while True:

    print("\n")
    print("============================")
    print("   HOTELPRO MANAGEMENT SYSTEM")
    print("============================")

    print("1. Add New Room")
    print("2. View All Rooms")
    print("3. Search Room")
    print("4. Register Customer")
    print("5. View All Customers")
    print("6. Book Room")
    print("7. View All Bookings")
    print("8. Customer Check-in")
    print("9. Customer Check-Out")
    print("10. Cancel Booking")
    print("11. Add Food Charges")
    print("12. Add Laundry Charges")
    print("13. Customer Booking History")
    print("14. Hotel Dashboard")
    print("15. Exit")

    print("===================================")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        number = input("Enter Room Number: ")
        category = input(
            "Enter Category (Standard/Deluxe/Premium/Suite): "
        ).title()
        price = float(input("Enter Price Per Night: "))

        hotel.add_room(number, category, price)

    elif choice == "2":
        hotel.view_rooms()

    elif choice == "3":
        number = input("Enter Room Number: ")
        hotel.search_room(number)

    elif choice == "4":
        name = input("Enter Customer Name: ")
        mobile = input("Enter Mobile Number: ")
        email = input("Enter Email: ")

        hotel.register_customer(name, mobile, email)

    elif choice == "5":
        hotel.view_customers()

    elif choice == "6":
        customer_id = int(input("Enter Customer ID: "))
        room_number = input("Enter Room Number: ")
        nights = int(input("Enter Number of Nights: "))

        hotel.book_room(customer_id, room_number, nights)

    elif choice == "7":
        hotel.view_bookings()

    elif choice == "8":
        booking_id = int(input("Enter Booking ID: "))
        hotel.check_in_customer(booking_id)

    elif choice == "9":
        booking_id = int(input("Enter Booking ID: "))
        hotel.check_out_customer(booking_id)

    elif choice == "10":
        booking_id = int(input("Enter Booking ID: "))
        hotel.cancel_booking(booking_id)

    elif choice == "11":
        booking_id = int(input("Enter Booking ID: "))
        amount = float(input("Enter Food Charges: "))

        hotel.add_food(booking_id, amount)

    elif choice == "12":
        booking_id = int(input("Enter Booking ID: "))
        amount = float(input("Enter Laundry Charges: "))

        hotel.add_laundry(booking_id, amount)

    elif choice == "13":
        customer_id = int(input("Enter Customer ID: "))
        hotel.show_customer_bookings(customer_id)

    elif choice == "14":
        hotel.show_dashboard()

    elif choice == "15":
        print("Thank you for using HotelPro!")
        break

    else:
        print("Invalid choice! Please try again.")
