// Name: Sourav | Program 4 - The bill arithmetic

const screenGuard = 99;
const backCover = 149;
const charger = 449;
const quantityCovers = 3;
const GST_PERCENT = 18;

const noteGiven = 2000;
let stock = 10;
const refund = -250;

// Operator precedence: multiplication runs before addition unless overridden with parentheses
const itemsTotal = screenGuard + backCover * quantityCovers + charger;
console.log("Items total:", itemsTotal);
console.log("99 + 149 * 3 + 449   =", 99 + 149 * 3 + 449);
console.log("(99 + 149) * 3 + 449 =", (99 + 149) * 3 + 449);

// GST and payable totals; note that .toFixed(2) returns a formatted STRING, not a number.
const gst = (itemsTotal * GST_PERCENT) / 100;
const payable = itemsTotal + gst;
console.log("\nGST at 18% :", gst);
console.log("Payable    :", payable);
console.log("Rounded    :", payable.toFixed(2));
console.log("Math.round :", Math.round(payable));

// Change breakdown using Math.floor(), modulo (%), and evenness test
const change = noteGiven - Math.round(payable);
console.log("\nCustomer gave", noteGiven + ", change to return:", change);
console.log("Hundred rupee notes to give:", Math.floor(change / 100));
console.log("Coins and small notes left :", change % 100);
console.log("Is the change an even number?", change % 2 === 0);

// Exponentiation: modern ** operator vs older Math.pow()
console.log("\nStorage in a 2^6 GB phone:", 2 ** 6, "GB");
console.log("Old way, Math.pow(2, 6)  :", Math.pow(2, 6));

// Postfix (stock++) returns the OLD value before incrementing; prefix (++stock) increments FIRST then returns the NEW value.
console.log("\nStock at open      :", stock);
stock++;
console.log("After one more came:", stock);
stock -= 2;
console.log("After two sales    :", stock);
console.log("stock++ returns the old value:", stock++, "and now stock is", stock);
console.log("++stock returns the new value:", ++stock);

// Math.abs strips negative sign; unary + converts numeric string to number
const numericText = +"45";
console.log("\nRefund entered as", refund, "shown to customer as", Math.abs(refund));
console.log("Unary plus turns '45' into a number:", numericText, "->", typeof numericText);
