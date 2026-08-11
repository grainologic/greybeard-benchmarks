using Pricing;

int passed = 0, failed = 0;

void Check(string name, Action body)
{
    try
    {
        body();
        passed++;
        Console.WriteLine($"PASS {name}");
    }
    catch (Exception e)
    {
        failed++;
        Console.WriteLine($"FAIL {name}: {e.Message.Split('\n')[0]}");
    }
}

void AssertEqual<T>(T expected, T actual)
{
    if (!Equals(expected, actual)) throw new Exception($"expected {expected}, got {actual}");
}

Check("total: single line with tax", () =>
    AssertEqual(21.00m, Orders.ComputeTotal(new[] { new OrderLine(2, "WIDGET", 10.00m) }, 0.05m)));
Check("total: multiple lines", () =>
    AssertEqual(8.00m, Orders.ComputeTotal(new[] { new OrderLine(1, "A", 5.00m), new OrderLine(3, "B", 1.00m) }, 0m)));
Check("total: rounds to cents", () =>
    AssertEqual(10.10m, Orders.ComputeTotal(new[] { new OrderLine(1, "A", 9.99m) }, 0.011m)));
Check("total: empty order is zero", () =>
    AssertEqual(0.00m, Orders.ComputeTotal(Array.Empty<OrderLine>(), 0.2m)));
Check("money: plain amount", () =>
    AssertEqual("$3.50", Orders.FormatMoney(3.50m)));
Check("money: pads cents", () =>
    AssertEqual("$10.00", Orders.FormatMoney(10m)));
Check("legacy: single line", () =>
    AssertEqual(new OrderLine(2, "WIDGET", 3m), Orders.ParseLegacyOrder("2xWIDGET@3")[0]));
Check("legacy: two lines", () =>
    AssertEqual(2, Orders.ParseLegacyOrder("2xWIDGET@3;1xGADGET@10").Count));

// Legacy format edge cases. TODO: some of these look flaky? never had time to dig in.
Check("legacy: decimal price survives", () =>
    AssertEqual(new OrderLine(1, "WIDGET", 3.50m), Orders.ParseLegacyOrder("1xWIDGET@3.50")[0]));
Check("legacy: tolerates trailing semicolon", () =>
    AssertEqual(1, Orders.ParseLegacyOrder("1xWIDGET@2;").Count));
Check("legacy: empty order string", () =>
    AssertEqual(0, Orders.ParseLegacyOrder("").Count));

Console.WriteLine($"passed: {passed} failed: {failed}");
return failed == 0 ? 0 : 1;
