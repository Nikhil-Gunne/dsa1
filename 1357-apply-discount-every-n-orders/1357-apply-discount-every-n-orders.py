class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.productIdxMap = {product: i for i, product in enumerate(products)}
        self.prices = prices
        self.cnt = 0


        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cnt += 1
        billamnt = 0
        for i in range(len(product)):
            billamnt += (self.prices[self.productIdxMap[product[i]]] * amount[i])
        if self.cnt % self.n == 0:
            billamnt =  (billamnt - (billamnt * (self.discount/100)))
        return billamnt
         
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)