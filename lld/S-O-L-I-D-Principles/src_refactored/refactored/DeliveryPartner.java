package refactored;

interface PickupPartner {
    void pickup(Order order);
}

public interface DeliveryPartner extends PickupPartner {
    void deliver(Order order);
}

class InHouseDeliveryPartner implements DeliveryPartner {
    public void pickup(Order order)  { System.out.println("Partner picked up order " + order.getOrderId()); }
    public void deliver(Order order) { System.out.println("Partner delivering order " + order.getOrderId()); }
}

// Third-party partners can ONLY pick up, not deliver — so they implement PickupPartner only.
class ThirdPartyPickupPartner implements PickupPartner {
    public void pickup(Order order) { System.out.println("Third-party picked up order " + order.getOrderId()); }
}