class Order:
    def __init__(self,item,price):
        self.item=item
        self.price=price
    def __gt__(self,od2):
        return self.price > od2.price

od1=Order("chips",20)
od2=Order("tea",15)
print(od1>od2)