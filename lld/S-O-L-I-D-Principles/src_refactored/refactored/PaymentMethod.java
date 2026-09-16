package refactored;
//public void processPayment() {
//
//    if (paymentMethod.equals("CARD")) {
//        System.out.println("Processing Card payment");
//    }
//    else if (paymentMethod.equals("UPI")) {
//        System.out.println("Processing UPI payment");
//    }
//    else if (paymentMethod.equals("PAYPAL")) {
//        System.out.println("Processing PayPal payment");
//    }
//    else if (paymentMethod.equals("CASH")) {
//        System.out.println("Cash on delivery");
//    }
//}
public interface PaymentMethod {
    void process();
    void refund();
}

class CardPayment implements PaymentMethod {
    public void process() { System.out.println("Processing Card payment"); }
    public void refund()  { System.out.println("Refunding Card payment"); }
}

class UpiPayment implements PaymentMethod {
    public void process() { System.out.println("Processing UPI payment"); }
    public void refund()  { System.out.println("Refunding UPI payment"); }
}

class PaypalPayment implements PaymentMethod {
    public void process() { System.out.println("Processing PayPal payment"); }
    public void refund()  { System.out.println("Refunding PayPal payment"); }
}

class CashPayment implements PaymentMethod {
    public void process() { System.out.println("Cash on delivery"); }
    public void refund()  { System.out.println("Cash refund on delivery"); }
}

class ApplePayPayment implements PaymentMethod {
    public void process() { System.out.println("Processing Apple Pay payment"); }
    public void refund()  { System.out.println("Refunding Apple Pay payment"); }
}