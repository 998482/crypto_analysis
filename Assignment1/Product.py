class Product:
    count=0
    def __init__(self,name,price):
        self.name=name
        self.price=price
        Product.count=Product.count+1
    def track_product(self):
        print(f"Product name:{self.name},price of product:{self.price}")
    @staticmethod
    def cal_discount(discount,price):
        discount=price-(price*discount/100)
        print(f"Discounted price{discount }")
    @classmethod
    def Track_order(cls):
        print("total prodeucts:",cls.count)
p=Product("Laptop",50000)
p.cal_discount(10,50000)
p.track_product()


        

    
