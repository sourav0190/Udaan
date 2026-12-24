// Name: Prachi | Program 9 - Scope, closures and functions passed as arguments

const SHOP = "Sharma Mobile Point"; // global, visible everywhere
const prices = [99, 149, 449];

// 1. Global constant is readable inside functions; local variables stay trapped inside
function openCounter(staff, code) {
  const localBadge = `${staff} opened ${code}`; // local scope only
  return `${localBadge} at ${SHOP}`;
}
console.log(openCounter("Vikas", "C-01"));
// console.log(localBadge); // ReferenceError: localBadge is not defined

// 2. Closure capturing shopName and a private bill counter
function makeReceiptPrinter(shopName) {
  let printed = 0;
  return function () {
    printed++;
    return `--- ${shopName} --- Bill ${String(printed).padStart(3, "0")}`;
  };
}
const printReceipt = makeReceiptPrinter(SHOP);
console.log(printReceipt());
console.log(printReceipt());

// 3. Independent closure generators each keep their own private count
function makeBillNumberGenerator(prefix) {
  let count = 0;
  return function () {
    count++;
    return `${prefix}-${String(count).padStart(4, "0")}`;
  };
}
const nextRec = makeBillNumberGenerator("REC");
const nextRep = makeBillNumberGenerator("REP");
console.log("\n" + nextRec());
console.log(nextRec());
console.log(nextRec());
console.log(nextRep(), "<- a separate counter of its own");
console.log(nextRec());

// 4. Three arrow functions sharing one private cash variable via closure
function openTill(opening) {
  let cash = opening;
  return {
    add: (amt) => (cash += amt),
    remove: (amt) => (cash -= amt),
    balance: () => cash,
  };
}
const till = openTill(2000);
console.log(`\nOpening     : ${till.balance()}`);
console.log(`After sale  : ${till.add(845)}`);
console.log(`After change: ${till.remove(155)}`);
console.log(`Cash now    : ${till.balance()}`);
console.log("Can it be changed from outside? till.cash is", till.cash);

// 5. Higher-order function accepting a callback action
function applyToAll(values, action) {
  const out = [];
  for (const val of values) {
    out.push(action(val));
  }
  return out;
}
console.log("\nWith GST  :", applyToAll(prices, (p) => Number((p * 1.18).toFixed(2))));
console.log("As labels :", applyToAll(prices, (p) => `Rs ${p}`));
console.log("Doubled   :", applyToAll(prices, (p) => p * 2));

// 6. Function factory returning specialized discount functions
function makeDiscounter(percent) {
  return (amount) => Number((amount - (amount * percent) / 100).toFixed(2));
}
const tenOff = makeDiscounter(10);
const festivalOff = makeDiscounter(25);
console.log(`\n10% off 1000     : ${tenOff(1000)}`);
console.log(`Festival off 1000: ${festivalOff(1000)}`);
