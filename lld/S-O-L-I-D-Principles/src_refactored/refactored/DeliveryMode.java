package refactored;

public interface DeliveryMode {
    void assign();
}

class BikeDelivery implements DeliveryMode {
    public void assign() { System.out.println("Assigning bike partner"); }
}

class CarDelivery implements DeliveryMode {
    public void assign() { System.out.println("Assigning car partner"); }
}

class BicycleDelivery implements DeliveryMode {
    public void assign() { System.out.println("Assigning bicycle partner"); }
}

class DroneDelivery implements DeliveryMode {
    public void assign() { System.out.println("Assigning drone"); }
}