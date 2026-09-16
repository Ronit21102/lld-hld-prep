package refactored;

import java.util.*;

public class Order {
    private int orderId;
    private String customerName;
    private String customerEmail;
    private String customerPhone;
    private List<Item> items = new ArrayList<>();

    public Order(int orderId, String customerName, String customerEmail, String customerPhone) {
        this.orderId = orderId;
        this.customerName = customerName;
        this.customerEmail = customerEmail;
        this.customerPhone = customerPhone;
    }

    public void addItem(Item item) { items.add(item); }

    public double calculateTotal() {
        double total = 0;
        for (Item item : items) total += item.getPrice();
        if (items.size() >= 5) total *= 0.9;   // bulk discount
        return total;
    }

    public int getOrderId() { return orderId; }
    public String getCustomerName() { return customerName; }
    public String getCustomerEmail() { return customerEmail; }
    public String getCustomerPhone() { return customerPhone; }
    public List<Item> getItems() { return items; }

    public void printOrderSummary() {
        System.out.println("Order ID: " + orderId);
        System.out.println("Customer: " + customerName);
        for (Item item : items) System.out.println("  " + item.getName() + " - " + item.getPrice());
        System.out.println("Total: " + calculateTotal());
    }
}