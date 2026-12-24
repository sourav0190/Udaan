// Name: Sourav | Program 2 - Every kind of value the shop deals with

const shopName = "Sharma Mobile Point";      // string
const rechargeAmount = 239;                  // number
const discount = 12.5;                       // number, there is no separate float in JS
const isPaid = true;                         // boolean
const upiId = null;                          // null: we know there is no value
let deliveryBoy;                             // undefined: nothing was ever put in
const dailyTarget = 250000n;                 // bigint, for very large whole numbers
const receiptTag = Symbol("receipt");

const plan = { name: "Smart 239", validity: 28 };
const brands = ["Samsung", "Redmi", "Vivo"];

// Print every primitive value aligned with its typeof result
console.log("shopName       ", shopName, "->", typeof shopName);
console.log("rechargeAmount ", rechargeAmount, "->", typeof rechargeAmount);
console.log("discount       ", discount, "->", typeof discount);
console.log("isPaid         ", isPaid, "->", typeof isPaid);
console.log("upiId          ", upiId, "->", typeof upiId);
console.log("deliveryBoy    ", deliveryBoy, "->", typeof deliveryBoy);
console.log("dailyTarget    ", `${dailyTarget}n`, "->", typeof dailyTarget);
console.log("receiptTag     ", receiptTag.toString(), "->", typeof receiptTag);

// typeof null returns "object" due to a famous bug from 1995; fixing it now would break legacy web code.
console.log("\ntypeof null is", typeof null, "which is wrong, but it can never be changed now");
console.log("null == undefined  ", null == undefined);   // loose equality treats them as equal
console.log("null === undefined ", null === undefined);  // strict equality checks type too

// NaN results from failed numeric conversion; by IEEE 754 rules, NaN is never equal to anything, even itself.
const badNumber = Number("two hundred");
console.log("\nNumber('two hundred') =", badNumber, "-> typeof", typeof badNumber);
console.log("Is it NaN?             ", Number.isNaN(badNumber));
console.log("NaN === NaN            ", NaN === NaN, "(nothing equals NaN, not even itself)");

// Infinity, integer checks, and max safe integer limit
console.log("1 / 0                  ", 1 / 0);
console.log("-1 / 0                 ", -1 / 0);
console.log("Is 239 a whole number?", Number.isInteger(rechargeAmount));
console.log("Is 12.5 a whole number?", Number.isInteger(discount));
console.log("Biggest safe number    ", Number.MAX_SAFE_INTEGER);

// Arrays report typeof "object", so Array.isArray() is the reliable check
console.log("\nplan   ->", typeof plan);
console.log("brands ->", typeof brands, "but Array.isArray says", Array.isArray(brands));

// Binary floating-point cannot represent 0.1 and 0.2 exactly, so money should always be rounded before display.
console.log("\n0.1 + 0.2 =", 0.1 + 0.2);
console.log("Which is why money is rounded:", (0.1 + 0.2).toFixed(2));
