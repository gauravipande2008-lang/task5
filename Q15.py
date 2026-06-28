class UPIPayment:
    def pay(self, amount):
        print(f"UPI Payment of ₹{amount} successful.")


class CardPayment:
    def pay(self, amount):
        print(f"Card Payment of ₹{amount} authorized.")


def process_payment(gateway_obj, amount):
    gateway_obj.pay(amount)


process_payment(UPIPayment(), 500)
process_payment(CardPayment(), 1200)