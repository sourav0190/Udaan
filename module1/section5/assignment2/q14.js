// Name: Sourav | Program 14 - Working with objects

const sale = {
  invoice: "SMP-2026-07-000472-KB",
  customer: "rohit verma",
  counter: "Accessories",
  amount: 1450,
  gst: 261,
  paid: true,
};

const pairs = [["Recharge", 838], ["Repair", 3300], ["Accessories", 2147]];

// 1. Object.keys(), Object.values(), and Object.entries() with destructuring
console.log("Keys  :", Object.keys(sale));
console.log("Values:", Object.values(sale));
console.log("\nEvery field, one per line:");
for (const [key, value] of Object.entries(sale)) {
  console.log(`  ${key.padEnd(10)}: ${value}`);
}

// 2. Filter only numeric fields from Object.entries() and sum them with reduce()
const numericFields = Object.entries(sale).filter(([, value]) => typeof value === "number");
const numericTotal = numericFields.reduce((sum, [, value]) => sum + value, 0);
console.log("\nNumeric fields:", numericFields);
console.log(`Their total   : ${numericTotal}`);

// 3. Check property existence with both `in` and Object.hasOwn()
console.log(`\nHas a 'coupon' field? ${"coupon" in sale} | ${Object.hasOwn(sale, "coupon")}`);
console.log(`Has an 'amount' field? ${"amount" in sale && Object.hasOwn(sale, "amount")}`);

// 4. Non-mutating copies via spread and Object.assign()
const discountedCopy = { ...sale, amount: 1305, gst: 234.9 };
const mergedCopy = Object.assign({}, sale, { paid: false });
console.log(`\nOriginal amount: ${sale.amount} | Copy amount: ${discountedCopy.amount}`);
console.log(`Merged, paid is now: ${mergedCopy.paid} | original still: ${sale.paid}`);

// 5. Object.freeze() prevents property changes; in non-strict mode, writes silently do nothing (no error thrown).
const rates = Object.freeze({ gst: 18, delivery: 30 });
rates.gst = 28; // silently ignored because rates is frozen
console.log("\nAfter trying to change a frozen object:", rates);
console.log("Is it frozen?", Object.isFrozen(rates));

// 6. Convert pairs -> object with Object.fromEntries() and back with Object.entries()
const fromPairs = Object.fromEntries(pairs);
console.log("\nFrom pairs  :", fromPairs);
console.log("Back to pairs:", Object.entries(fromPairs));

// 7. Convert name to Title Case by chaining split(), map(), and join()
const titleCustomer = sale.customer
  .split(" ")
  .map((w) => w[0].toUpperCase() + w.slice(1).toLowerCase())
  .join(" ");
console.log(`\nName as stored: ${sale.customer}`);
console.log(`Title case    : ${titleCustomer}`);

// 8. Split invoice code, convert serial to number, and read last segment with at(-1)
const invoiceParts = sale.invoice.split("-");
console.log("\nInvoice parts:", invoiceParts);
console.log(`Serial number: ${Number(invoiceParts[3])}`);
console.log(`Branch       : ${invoiceParts.at(-1)}`);

// 9. Build a summary line using join(" | ")
const summaryLine = [
  titleCustomer,
  sale.counter,
  `Rs ${sale.amount.toLocaleString("en-IN")}`,
  sale.paid ? "PAID" : "DUE",
].join(" | ");
console.log(`\nSummary: ${summaryLine}`);

// 10. Generate a 6-month EMI list with Array.from() and six zeros with fill()
const emiPlan = Array.from({ length: 6 }, (_, i) => `  Month ${i + 1}: 2000.00`);
console.log("\nEMI plan:");
for (const line of emiPlan) {
  console.log(line);
}
console.log("A row of six zeros:", new Array(6).fill(0));
