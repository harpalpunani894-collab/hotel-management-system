class customer:
    def __init__(self,customer_id,name,mobile,email):
        self.customer_id = customer_id
        self.name = name
        self.mobile = mobile
        self.emaile = email

    def display_customer(self):
        print("------------------------------------")
        print("Customer ID :", self.customer_id)
        print("Name        :", self.name)
        print("Mobile      :",self.mobile)
        print("Email       :",self.emaile)
        