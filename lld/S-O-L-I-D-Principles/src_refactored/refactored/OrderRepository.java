package refactored;

public interface OrderRepository {
    void save(Order order);
}

class MySqlOrderRepository implements OrderRepository {
    public void save(Order order) {
        System.out.println("Connecting to MySQL...");
        System.out.println("Saving order " + order.getOrderId());
    }
}

class PostgresOrderRepository implements OrderRepository {
    public void save(Order order) {
        System.out.println("Connecting to PostgreSQL...");
        System.out.println("Saving order " + order.getOrderId());
    }
}