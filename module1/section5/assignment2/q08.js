// Name: Sourav | Program 8 - Functions that bend to fit

const cart = [99, 149, 449, 1200];
const morning = [845, 1200];
const evening = [449, 990];

const baseOffer = { discount: 10, freeDelivery: false };

// 1. Default parameters let callers omit trailing args or pass undefined to skip a middle arg
function finalBill(amount, gstPercent = 18, deliveryFee = 30, freeAbove = 1000) {
  const gst = Number(((amount * gstPercent) / 100).toFixed(2));
  const delivery = amount >= freeAbove ? 0 : deliveryFee;
  const total = Number((amount + gst + delivery).toFixed(2));
  return { amount, gst, delivery, total };
}

console.log("Default rules   :", finalBill(800));
console.log("Big bill        :", finalBill(1500));
console.log("Repair GST 12%  :", finalBill(800, 12));
console.log("No delivery fee :", finalBill(800, 18, 0));
console.log("Skip the middle :", finalBill(800, undefined, 50));

// 2. Passing null does NOT trigger the default parameter because null is an explicit value (unlike undefined).
const nullBill = finalBill(800, null);
console.log(`null is not missing: ${nullBill.gst} <- 0 percent GST, not 18`);

// 3. Rest parameter (...amounts) gathers any number of arguments into an array
function billTotal(customer, ...amounts) {
  let sum = 0;
  for (const amt of amounts) {
    sum += amt;
  }
  return `${customer} bought ${amounts.length} items for ${sum}`;
}

console.log("\n" + billTotal("Rohit", 99, 149, 449));
console.log(billTotal("Meena", 239));
console.log(billTotal("Salim"));
// 4. Spread expands an array into separate arguments for both billTotal() and Math.max()
console.log(billTotal("Anjali", ...cart));
console.log("Math.max needs separate arguments:", Math.max(...cart));

// 5. Spread joins arrays and clones them without mutating the original
const wholeDay = [...morning, ...evening];
const withNewSale = [...wholeDay, 2400];
console.log("\nWhole day       :", wholeDay);
console.log("With a new sale :", withNewSale);
console.log("Original is safe:", wholeDay);

// 6. Spread on an object creates a copy with overridden and added properties
const festivalOffer = { ...baseOffer, discount: 25, gift: "screen guard" };
console.log("\nBase offer     :", baseOffer);
console.log("Festival offer :", festivalOffer);

// 7. Object and array destructuring (with rest)
const { total, gst } = finalBill(1500);
const [first, second, ...rest] = wholeDay;
console.log(`\nPulled out of the bill: total ${total} gst ${gst}`);
console.log(`First: ${first} Second: ${second} Rest:`, rest);

// 8. Destructuring directly inside a function's parameter list with a default value
function describeSale({ item, rate, qty = 1 }) {
  return `${qty} x ${item} at ${rate} = ${rate * qty}`;
}
console.log("\n" + describeSale({ item: "Back Cover", rate: 149, qty: 3 }));
console.log(describeSale({ item: "Charger", rate: 449 }));
