class Computer:
  def __init__(self):
    self.__maxprice = 900

  def sell(self):
    print("Selling Price: {}".format(self.__maxprice))

  def setMaxPrice(self, price):
    self.__maxprice = price
    
comp1 = Computer()
comp1.sell()
comp1.__maxprice=100  #direct changing of attribute value can't change it
comp1.sell()
comp1.setMaxPrice(100) #only using method inside same class can change it's value
comp1.sell()