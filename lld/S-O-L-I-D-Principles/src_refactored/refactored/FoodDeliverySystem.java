package refactored;

public class FoodDeliverySystem {

    private final PaymentMethod paymentMethod;
    private final OrderRepository orderRepository;
    private final NotificationChannel notificationChannel;
    private final InvoiceGenerator invoiceGenerator;
    private final RestaurantOrderService restaurantOrderService;
    private final DeliveryService deliveryService;

    public FoodDeliverySystem(PaymentMethod paymentMethod,
                              OrderRepository orderRepository,
                              NotificationChannel notificationChannel,
                              InvoiceGenerator invoiceGenerator,
                              RestaurantOrderService restaurantOrderService,
                              DeliveryService deliveryService) {
        this.paymentMethod = paymentMethod;
        this.orderRepository = orderRepository;
        this.notificationChannel = notificationChannel;
        this.invoiceGenerator = invoiceGenerator;
        this.restaurantOrderService = restaurantOrderService;
        this.deliveryService = deliveryService;
    }

    public void placeOrder(Order order) {
        paymentMethod.process();
        orderRepository.save(order);
        notificationChannel.send();
        invoiceGenerator.generate(order);
        restaurantOrderService.acceptOrder(order);
        restaurantOrderService.prepareOrder(order);
        deliveryService.fulfill(order);
        System.out.println("Order completed");
    }

    public void cancelOrder(Order order) {
        paymentMethod.refund();
        System.out.println("Order " + order.getOrderId() + " cancelled");
    }
}