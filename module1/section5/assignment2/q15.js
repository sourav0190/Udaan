// Name: Sourav | Program 15 - The day book

const RAW_SALES = [
  "REC-0001|rohit verma|Recharge|239|1|PAID|2026-07-27T10:05:00",
  "ACC-0002|  MEENA   kumari |Accessories|99|3|PAID|2026-07-27T11:20:00",
  "REP-0003|salim  ansari|Repair|2400|1|DUE|2026-07-27T12:45:00",
  "ACC-0004|anjali SHARMA|Accessories|449|2|PAID|2026-07-27T14:10:00",
  "REC-0005|farhan  khan|Recharge|599|1|PAID|2026-07-27T16:30:00",
  "REP-0006|rohit  verma|Repair|900|1|DUE|2026-07-27T17:15:00",
  "ACC-0007|meena kumari|Accessories|149|4|PAID|2026-07-27T18:00:00",
];

const SHOP = "Sharma Mobile Point";
const GST_PERCENT = 18;
const DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const MONTH_NAMES = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];

// For the days-old calculation, treat "today" as 2026-07-30T10:00:00.
const TODAY = new Date("2026-07-30T10:00:00");

// 1. Helper arrow functions
const toTitleCase = (name) =>
  name
    .trim()
    .split(" ")
    .filter((word) => word.length > 0)
    .map((word) => word[0].toUpperCase() + word.slice(1).toLowerCase())
    .join(" ");

const money = (value) => Number(value.toFixed(2));
const rupees = (value) => `Rs ${value.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;

// 2. Parse each pipe-separated raw sale line into a structured object
function parseSale(line) {
  const [invoice, rawCustomer, counter, rawRate, rawQty, status, timestamp] = line.split("|");
  const rate = Number(rawRate);
  const qty = Number(rawQty);
  const amount = money(rate * qty);
  const gst = money((amount * GST_PERCENT) / 100);
  const total = money(amount + gst);
  return {
    invoice,
    customer: toTitleCase(rawCustomer),
    counter,
    rate,
    qty,
    amount,
    gst,
    total,
    paid: status === "PAID",
    status,
    date: new Date(timestamp),
  };
}

// 3. Classify sale time into Morning, Afternoon, or Evening using switch (true)
function slotOf(sale) {
  const hour = sale.date.getHours();
  switch (true) {
    case hour < 12:
      return "Morning";
    case hour < 17:
      return "Afternoon";
    default:
      return "Evening";
  }
}

// 4. Generic grouping helper using reduce() and a key-selector callback
function groupTotals(list, keyOf) {
  return list.reduce((acc, item) => {
    const key = keyOf(item);
    acc[key] = money((acc[key] || 0) + item.total);
    return acc;
  }, {});
}

// 5. Parse all raw sales and print the formatted day book
const sales = RAW_SALES.map(parseSale);
const firstDate = sales[0].date;
const readableDate = `${DAY_NAMES[firstDate.getDay()]}, ${firstDate.getDate()} ${MONTH_NAMES[firstDate.getMonth()]} ${firstDate.getFullYear()}`;
const eqBorder = "=".repeat(61);
const dashBorder = "-".repeat(61);

console.log(eqBorder);
console.log(`${SHOP.toUpperCase()}`.padStart(40));
console.log(`DAY BOOK - ${readableDate}`.padStart(44));
console.log(eqBorder);
console.log(
  "INVOICE".padEnd(10) +
  "CUSTOMER".padEnd(17) +
  "COUNTER".padEnd(13) +
  "QTY".padStart(3) +
  "AMOUNT".padStart(10) +
  "STATUS".padStart(8)
);
console.log(dashBorder);

for (const s of sales) {
  console.log(
    s.invoice.padEnd(10) +
    s.customer.padEnd(17) +
    s.counter.padEnd(13) +
    String(s.qty).padStart(3) +
    s.total.toFixed(2).padStart(10) +
    s.status.padStart(8)
  );
}
console.log(dashBorder);

// 6. Totals using filter() and reduce()
const grandTotal = money(sales.reduce((sum, s) => sum + s.total, 0));
const collected = money(sales.filter((s) => s.paid).reduce((sum, s) => sum + s.total, 0));
const pending = money(grandTotal - collected);
const gstPayable = money(sales.reduce((sum, s) => sum + s.gst, 0));

console.log(`${"Bills".padEnd(20)}${String(sales.length).padStart(8)}`);
console.log(`${"Grand total".padEnd(20)}${grandTotal.toFixed(2).padStart(8)}`);
console.log(`${"Collected".padEnd(20)}${collected.toFixed(2).padStart(8)}`);
console.log(`${"Pending".padEnd(20)}${pending.toFixed(2).padStart(8)}`);
console.log(`${"GST to deposit".padEnd(20)}${gstPayable.toFixed(2).padStart(8)}`);
console.log(eqBorder);

// 7. Breakdowns using the reusable groupTotals() helper
const byCounter = groupTotals(sales, (s) => s.counter);
const bySlot = groupTotals(sales, slotOf);
const byCustomer = groupTotals(sales, (s) => s.customer);

console.log("\nBY COUNTER");
for (const [label, amt] of Object.entries(byCounter)) {
  console.log(`  ${label.padEnd(14)}${rupees(amt).padStart(12)}`);
}

console.log("\nBY TIME OF DAY");
for (const [label, amt] of Object.entries(bySlot)) {
  console.log(`  ${label.padEnd(14)}${rupees(amt).padStart(12)}`);
}

console.log("\nBY CUSTOMER, BIGGEST FIRST");
const sortedCustomers = Object.entries(byCustomer).sort((a, b) => b[1] - a[1]);
for (const [label, amt] of sortedCustomers) {
  console.log(`  ${label.padEnd(16)}${rupees(amt).padStart(12)}`);
}

// 8. Action list for unpaid bills, sorted biggest first (handles empty case with if)
const unpaid = sales.filter((s) => !s.paid).sort((a, b) => b.total - a.total);
console.log("\nACTION LIST");
if (unpaid.length === 0) {
  console.log("  No pending bills to follow up");
} else {
  for (const bill of unpaid) {
    const daysOld = Math.floor((TODAY - bill.date) / (24 * 60 * 60 * 1000));
    console.log(`  Follow up ${bill.customer} for ${rupees(bill.total)} (${bill.invoice}, ${daysOld} days old)`);
  }
}

// 9. Quick checks using some, every, Math.max with spread, average, and repeat customers
const totals = sales.map((s) => s.total);
const customerCounts = sales.reduce((acc, s) => {
  acc[s.customer] = (acc[s.customer] || 0) + 1;
  return acc;
}, {});
const repeatCustomers = Object.entries(customerCounts)
  .filter(([, count]) => count > 1)
  .map(([name]) => name);

console.log("\nQUICK CHECKS");
console.log(`  Any bill above 2500? ${sales.some((s) => s.total > 2500)}`);
console.log(`  Every bill above 200? ${sales.every((s) => s.total > 200)}`);
console.log(`  Biggest single bill  ${Math.max(...totals)}`);
console.log(`  Average bill         ${money(grandTotal / sales.length)}`);
console.log(`  Repeat customers     ${repeatCustomers.join(", ")}`);

// 10. JSON report for the accountant and round-trip type verification
const report = {
  shop: SHOP,
  date: firstDate.toISOString().slice(0, 10),
  bills: sales.length,
  grandTotal,
  collected,
  pending,
  gstPayable,
  byCounter,
};
const jsonReport = JSON.stringify(report, null, 2);
const parsedReport = JSON.parse(jsonReport);
console.log("\nJSON FOR THE ACCOUNTANT");
console.log(jsonReport);
console.log(`\nRead back correctly? ${parsedReport.grandTotal === report.grandTotal} | type: ${typeof parsedReport.grandTotal}`);
