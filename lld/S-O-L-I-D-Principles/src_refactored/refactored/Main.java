package refactored;

public class Main {
    public static void main(String[] args) {

        Order order = new Order(212, "ronit", "ronit21102@gmail.com", "7061414395");
        order.addItem(new Item("Pizza", 250));
        order.addItem(new Item("Coke", 50));

        PaymentMethod payment = new CardPayment();
        OrderRepository repo = new PostgresOrderRepository();
        NotificationChannel notifier = new EmailNotification(order.getCustomerEmail());
        InvoiceGenerator invoice = new PdfInvoiceGenerator();
        RestaurantOrderService restaurant = new RestaurantOrderService();
        DeliveryService delivery = new DeliveryService(new BikeDelivery(), new InHouseDeliveryPartner());

        FoodDeliverySystem fds = new FoodDeliverySystem(
                payment, repo, notifier, invoice, restaurant, delivery);

        fds.placeOrder(order);

        System.out.println("\n--- Cancelling ---\n");
        fds.cancelOrder(order);
    }
}