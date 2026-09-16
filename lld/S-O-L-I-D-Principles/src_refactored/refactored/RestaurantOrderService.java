package refactored;

public class RestaurantOrderService {
    public void acceptOrder(Order order) { System.out.println("Restaurant accepted order " + order.getOrderId()); }
    public void prepareOrder(Order order) { System.out.println("Preparing food for order " + order.getOrderId()); }
}

class RestaurantCommissionService {
    public void calculateCommission(Order order) {
        System.out.println("Calculating restaurant commission for order " + order.getOrderId());
    }
}

class RestaurantReportService {
    public void generateReport() { System.out.println("Generating restaurant report"); }
}