
from abc import ABC, abstractmethod

class PaymentProcessor(ABC):

    @abstractmethod
    def pay(self, amount):
        pass
    @abstractmethod
    def refund(self, amount):
        pass

class PayPalProcessor(PaymentProcessor):
    def pay(self, amount):
        self._connect_to_paypal()
        self._verify_account()
        return f"PayPal : $ {amount} paid Successfully!"
    def refund(self, amount):
        self._process_refund()
        return f"PayPal : $ {amount} refunded!"

    def _connect_to_paypal(self):
        print("🔗 Connecting to PayPal!")
    def _verify_account(self):
        print("👤 Verifying account!")
    def _process_refund(self):
        print('✅ Processing refund...')


def checkout(processor, amount):
    print(f"\n🔄 Processing ${amount} payment : ")
    result = processor.pay(amount)
    print(result)

def process_refund(processor, amount):
    print(f"\n✅ Refunding ${amount} : ")
    result = processor.refund(amount)
    print(result)

print("="*50)
print("-----PAYPAL PAYMENT SYSTEM-----")
print("="*50)

paypal = PayPalProcessor()

checkout(paypal, 100)
process_refund(paypal, 25)
