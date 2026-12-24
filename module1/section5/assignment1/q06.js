// Name: Sourav | Program 6 - Deciding who gets the offer

const billAmount = 1174;
const isRegularCustomer = true;
const hasCoupon = false;
const walletBalance = 0;
let referralCode = null;

// Logical operators &&, ||, ! and one combined condition using brackets
console.log("Bill above 1000 AND regular customer:", billAmount > 1000 && isRegularCustomer);
console.log("Regular customer OR has a coupon    :", isRegularCustomer || hasCoupon);
console.log("Does NOT have a coupon              :", !hasCoupon);
console.log("Combined rule                       :", (billAmount > 1000 && isRegularCustomer) || (!hasCoupon && billAmount >= 500));

// Short-circuiting: false && x stops immediately at false; true || x stops immediately at true.
// The right-hand side is never evaluated because the outcome is already guaranteed.
console.log("\nfalse && anything ->", false && "never evaluated");
console.log("true  || anything ->", true || "never evaluated");

// || returns the FIRST truthy value, not necessarily a boolean
const emptyName = "";
console.log("\nEmpty name falls back to:", emptyName || "Guest");

// 0 is falsy, so || wrongly treats a valid Rs 0 balance as missing.
// Nullish coalescing (??) only falls back for null or undefined, preserving 0.
console.log("Wallet shown with ||  :", walletBalance || "no balance", " <- 0 is falsy, so this is wrong");
console.log("Wallet shown with ??  :", walletBalance ?? "no balance", "          <- ?? only reacts to null and undefined");
console.log("Referral shown with ??:", referralCode ?? "none given");

// Nullish assignment (??=) assigns only when the variable is null or undefined
referralCode ??= "WALKIN";
console.log("Referral after ??=    :", referralCode);

// Ternary expressions for discount, tier, greeting message, and free delivery (no if statements)
const discountPercent = (billAmount > 1000 && isRegularCustomer) ? 10 : hasCoupon ? 5 : 0;
const discount = Number(((billAmount * discountPercent) / 100).toFixed(2));
const finalAmount = Number((billAmount - discount).toFixed(2));
const customerTier = finalAmount >= 2000 ? "Gold" : finalAmount >= 1000 ? "Silver" : "Bronze";
const message = isRegularCustomer ? "Thank you for coming back" : "Welcome to our shop";
const freeDelivery = finalAmount >= 1000 ? "yes" : "no";

console.log("\nDiscount percent :", discountPercent);
console.log("Discount         :", discount);
console.log("Final amount     :", finalAmount);
console.log("Customer tier    :", customerTier);
console.log("Message          :", message);
console.log("Free delivery    :", freeDelivery);
