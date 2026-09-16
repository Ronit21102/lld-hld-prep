package refactored;

public interface InvoiceGenerator {
    void generate(Order order);
}

class PdfInvoiceGenerator implements InvoiceGenerator {
    public void generate(Order order) { System.out.println("Generating PDF invoice for order " + order.getOrderId()); }
}

class HtmlInvoiceGenerator implements InvoiceGenerator {
    public void generate(Order order) { System.out.println("Generating HTML invoice for order " + order.getOrderId()); }
}

class ExcelInvoiceGenerator implements InvoiceGenerator {
    public void generate(Order order) { System.out.println("Generating Excel invoice for order " + order.getOrderId()); }
}