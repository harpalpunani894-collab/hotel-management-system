class billing:
    def generate_bill(self,booking):
        room_charge = booking.room.price * booking.nights
        extra_charges = booking.food_charge + booking.laundry_charge

        subtotal = room_charge + extra_charges

        discount = 0
        if subtotal >=10000:
            discount = subtotal * 10/100
        elif subtotal >= 5000:
            discount = subtotal * 5/100

        taxable_amount = subtotal -discount
        gst = taxable_amount *18 /100
        total = taxable_amount + gst

        booking.final_bill = total

        print("\n=========== HOTEL INVOICE ============")
        print("Booking ID     :",booking.booking_id)
        print("Customer Name  :",booking.customer.name)
        print("Room Number    :",booking.room.room_number)
        print("Room Charges   :Rs.",room_charge)
        print("Food Charges   :Rs.",booking.food_charge)
        print("Laundry Charges:Rs.",booking.laundry_charge)
        print("Subtotal       :Rs.",subtotal)
        print("Discount       :Rs.",discount)
        print("GST (18%)      :Rs.",gst)
        print("====================================")
        print("FINAL BILL     :Rs.",round(total,2))
        print("=====================================")
        