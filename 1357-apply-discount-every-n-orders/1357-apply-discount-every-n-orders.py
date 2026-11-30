class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.k_th_client = 1

    def getBill(self, product: List[int], amount: List[int]) -> float:
        total_bill = 0
        total_discount = 0
        for i in range(len(product)):
            total_bill += self.prices[self.products.index(product[i])] * amount[i]
        if self.k_th_client % self.n == 0:
            self.k_th_client +=1
            return total_bill * ((100 - self.discount) / 100)
        self.k_th_client +=1
        return total_bill

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)