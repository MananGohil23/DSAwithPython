class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count = 0
        self.catalogue = {}
        self.discount = discount
        self.prices = prices
        self.products = products
        self.n = n

        for i in range(len(products)):
            self.catalogue[products[i]] = self.catalogue.get(products[i], prices[i])

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = 0
        
        for num in product:
            bill += amount[product.index(num)]*self.catalogue[num]
        
        if self.count%self.n == 0:
            return bill*((100-self.discount)/100)
        else:
            return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)