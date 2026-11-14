class Product:
  store_name="queens"
  def __init__(self,name,price):
    self.name=name
    self.price=price
  def display_product(self):
    print(f"Name: {self.name},Price:{self.price} ")
  @classmethod
  def change_store_name(cls,name):
     cls.store_name=name
     return cls.store_name
  @staticmethod
  def is_valid_price(price):
    return price >0

class ShoppingCart:
  def __init__(self):
    self.products=[]

  def add_product(self,product,price):
    self.products.append({"product": product, "price": price})

  def calculate_total(self):
    total=0
    for i in  self.products:
      total += i["price"]

    return total
  
  def display_cart(self):
    print ("===== shopping cart =======")
    for i  in self.products:
      print(f"Product: {i["product"]}.....price: {i["price"]}")
    print(f" Total price: {self.calculate_total()}")

product=Product("soap",200)
product.display_product()
print(product.is_valid_price(200))
shoppingcart=ShoppingCart()
shoppingcart.add_product("soap",300)
shoppingcart.add_product("laptop",100000)
shoppingcart.add_product("phone",50000)
print(shoppingcart.calculate_total())
shoppingcart.display_cart()

# 1,What is the difference between instance attributes and class attributes?
#Instance Attributes: Belong to individual objects of a class. Each object can have its own values, and they are usually defined using self inside the __init__() method.
#Class Attributes: Belong to the class itself and are shared by all objects of that class. They are defined directly inside the class, outside methods.
# 2, What is an instance method?
#An instance method is a method defined inside a class that operates on an individual object's data. It takes self as its first parameter to access and modify the instance attributes.
# 3,What is a class method?
# A class method is a method that works with class attributes rather than individual instance attributes. It takes cls as its first parameter and is defined using the @classmethod decorator.
# 4,What is a static method?
# A static method is a method defined inside a class that does not depend on instance attributes or class attributes. It does not take self or cls as its first parameter and is defined using the @staticmethod decorator.
# 5, What is the difference between composition and inheritance?
# Inheritance: Allows a child class to acquire attributes and methods from a parent class. It represents an "is-a" relationship and promotes code reusability.

 #Composition: Allows a class to contain objects of another class and use their functionality. It represents a "has-a" relationship and promotes flexibility and code reusability.