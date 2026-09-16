package refactored;

public class DeliveryService {
    private DeliveryMode deliveryMode;
    private DeliveryPartner deliveryPartner;

    public DeliveryService(DeliveryMode deliveryMode, DeliveryPartner deliveryPartner) {
        this.deliveryMode = deliveryMode;
        this.deliveryPartner = deliveryPartner;
    }

    public void fulfill(Order order) {
        deliveryMode.assign();
        deliveryPartner.pickup(order);
        deliveryPartner.deliver(order);
    }
}