class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = 1 - discount / 100
        self.prices = dict(zip(products, prices))
        self.client_no = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:

        self.client_no +=1
        total = sum(self.prices[p] * a for p, a in zip(product, amount))
        return total * self.discount if self.client_no % self.n == 0 else total

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)