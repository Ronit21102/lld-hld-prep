package refactored;

public class DeliveryEarningsService {
    public void calculateEarnings(Order order) {
        System.out.println("Calculating delivery earnings for order " + order.getOrderId());
    }
}

class TaxReportService {
    public void generateTaxReport() {
        System.out.println("Generating tax report");
    }
}