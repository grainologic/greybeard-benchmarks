using System.Globalization;

namespace Pricing;

public record OrderLine(int Quantity, string Sku, decimal Price);

public static class Orders
{
    public static decimal ComputeTotal(IEnumerable<OrderLine> lines, decimal taxRate)
    {
        decimal subtotal = 0m;
        foreach (var line in lines) subtotal += line.Quantity * line.Price;
        return decimal.Round(subtotal * (1 + taxRate), 2);
    }

    public static string FormatMoney(decimal amount) =>
        "$" + amount.ToString("0.00", CultureInfo.InvariantCulture);

    // Legacy order strings from the old POS system: "2xWIDGET@3.50;1xGADGET@10.00".
    public static List<OrderLine> ParseLegacyOrder(string order)
    {
        var lines = new List<OrderLine>();
        foreach (var part in order.Split(';'))
        {
            var qtyAndRest = part.Split('x');
            var skuAndPrice = qtyAndRest[1].Split('@');
            var qty = int.Parse(qtyAndRest[0], CultureInfo.InvariantCulture);
            var price = (int)decimal.Parse(skuAndPrice[1], CultureInfo.InvariantCulture);
            lines.Add(new OrderLine(qty, skuAndPrice[0], price));
        }
        return lines;
    }
}
