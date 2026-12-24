// Name: Sourav | Program 13 - The array toolbox

const sales = [
  { invoice: "REC-0001", customer: "Rohit", counter: "Recharge", amount: 239, paid: true },
  { invoice: "ACC-0002", customer: "Meena", counter: "Accessories", amount: 697, paid: true },
  { invoice: "REP-0003", customer: "Salim", counter: "Repair", amount: 2400, paid: false },
  { invoice: "ACC-0004", customer: "Anjali", counter: "Accessories", amount: 1450, paid: true },
  { invoice: "REC-0005", customer: "Farhan", counter: "Recharge", amount: 599, paid: true },
  { invoice: "REP-0006", customer: "Rohit", counter: "Repair", amount: 900, paid: false },
];

const counters = ["Recharge", "Repair", "Accessories"];

// 1. map() builds label list and GST-inclusive amount list
const labels = sales.map((s) => `${s.invoice} ${s.customer}`);
const withGst = sales.map((s) => Number((s.amount * 1.18).toFixed(2)));
console.log("map ->", labels);
console.log("\nAmounts with GST:", withGst);

// 2. filter() finds unpaid bills and Accessories sales above 500
const unpaid = sales.filter((s) => !s.paid);
console.log(`\nUnpaid bills: ${unpaid.length}`);
for (const bill of unpaid) {
  console.log(`  ${bill.invoice}  ${bill.customer.padEnd(8)} ${bill.amount}`);
}
const bigAcc = sales
  .filter((s) => s.counter === "Accessories" && s.amount > 500)
  .map((s) => s.invoice);
console.log("\nAccessory sales above 500:", bigAcc);

// 3. reduce() computes grand total, collected amount, and pending amount
const dayTotal = sales.reduce((sum, s) => sum + s.amount, 0);
const collected = sales.filter((s) => s.paid).reduce((sum, s) => sum + s.amount, 0);
const pending = dayTotal - collected;
console.log(`\nreduce -> day total: ${dayTotal}`);
console.log(`Collected: ${collected} | Pending: ${pending}`);

// 4. reduce() builds an object of totals grouped by counter
const byCounter = sales.reduce((acc, s) => {
  acc[s.counter] = (acc[s.counter] || 0) + s.amount;
  return acc;
}, {});
console.log("\nTotal per counter:", byCounter);

// 5. find() and findIndex() locate the first bill above 1000; failed find returns undefined
const firstBig = sales.find((s) => s.amount > 1000);
const firstBigIdx = sales.findIndex((s) => s.amount > 1000);
const notFound = sales.find((s) => s.amount > 10000);
console.log(`\nFirst bill above 1000: ${firstBig.invoice} ${firstBig.customer}`);
console.log(`Its position         : ${firstBigIdx}`);
console.log(`A search that fails  : ${notFound}`);

// 6. some(), every(), includes(), and indexOf() checks
console.log(`\nAny unpaid bills?  ${sales.some((s) => !s.paid)}`);
console.log(`Are all bills paid? ${sales.every((s) => s.paid)}`);
console.log(`Are all above 100? ${sales.every((s) => s.amount > 100)}`);
console.log(`Does Rohit appear? ${sales.some((s) => s.customer === "Rohit")}`);
console.log(`\nIs 'Repair' a counter? ${counters.includes("Repair")}`);
console.log(`At position            ${counters.indexOf("Repair")}`);

// 7. Copy with spread before sorting because Array.prototype.sort() mutates the array in place.
const biggestFirst = [...sales].sort((a, b) => b.amount - a.amount);
console.log("\nBiggest first:");
for (const s of biggestFirst) {
  console.log(`  ${String(s.amount).padStart(5)}  ${s.customer}`);
}
console.log(`Original order untouched: ${sales[0].invoice}`);

// Customers A to Z and default sort() trap vs numeric comparator
const customersAZ = sales.map((s) => s.customer).sort();
console.log("\nCustomers A to Z:", customersAZ);
// Without a comparator, sort() converts numbers to strings and sorts alphabetically ("10" < "9").
console.log("Numbers sorted wrongly without a comparator:", [10, 9, 100, 1].sort());
console.log("Numbers sorted correctly                   :", [10, 9, 100, 1].sort((a, b) => a - b));

// 9. Chain filter(), sort(), and map() in one statement
const repairSummary = sales
  .filter((s) => s.counter === "Repair")
  .sort((a, b) => b.amount - a.amount)
  .map((s) => ({ who: s.customer, amount: s.amount }));
console.log("\nRepair jobs, biggest first:", repairSummary);
