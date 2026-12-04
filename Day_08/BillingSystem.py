class BillingSystem :
    def __init__(self):
        self.menu = {
            "Rice" : 100,
            "Wheat" : 110,
            "Sugar" : 120,
            "Coffee" : 80,
            "Cookies" : 50
        }

    def product_list(self):
        print("--------MENU---------")
        for item,rate in self.menu.items():
            print(item,":",rate)

    def calculate_bill(self):
        item = input("Enter Product :")
        if item in self.menu:
            qt = int(input("Enter Quantity :"))
            rate = self.menu[item]
            print("Rate :",rate)
            print("Total Amount :",rate * qt)
        else:
            print("Current stock of the product is not available. ")

bill = BillingSystem()
bill.product_list()
bill.calculate_bill()
