class computer:

    def __init__(self):
        self.__maxprice = 900
    
     def sell(self):
        print("Selling price: {}".fprmat(self.__maxprice))

     def setMaxprice(self, price):
        self.__maxprice = price

c = computer()
c.sell()

c._maxprice = 1000
c.sell()

c.serMaxPrice(1000)
c.sell()

    

