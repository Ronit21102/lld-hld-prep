package refactored;

public interface NotificationChannel {
    void send();
}

class EmailNotification implements NotificationChannel {
    private String to;
    public EmailNotification(String to) { this.to = to; }
    public void send() { System.out.println("Sending Email to " + to); }
}

class SmsNotification implements NotificationChannel {
    private String phone;
    public SmsNotification(String phone) { this.phone = phone; }
    public void send() { System.out.println("Sending SMS to " + phone); }
}

class PushNotification implements NotificationChannel {
    public void send() { System.out.println("Sending Push Notification"); }
}

class WhatsAppNotification implements NotificationChannel {
    private String phone;
    public WhatsAppNotification(String phone) { this.phone = phone; }
    public void send() { System.out.println("Sending WhatsApp message to " + phone); }
}