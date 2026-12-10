from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

    def refund(self, amount):
        print("Amount", amount, "refunded.")

class Razorpay(PaymentGateway):
    def pay(self, amount):
        print("Paid", amount, "via Razorpay")

r = Razorpay()
r.pay(500)
r.refund(500)