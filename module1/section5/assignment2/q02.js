// Name: Prachi | Program 2 - Deciding what to charge

const billAmount = 1450;
const isRegular = true;
const couponCode = "save10";
const walletBalance = 0;
const stockLeft = 3;

// 1. Plain if (no else) for free delivery
if (billAmount >= 1000) {
  console.log("Bill is above 1000, free delivery applies");
}

// 2. if ... else for customer greeting
if (isRegular) {
  console.log("Regular customer, greet by name");
} else {
  console.log("Welcome, new customer");
}

// 3. Full if / else if / else ladder — only the FIRST matching branch executes
let discountPercent = 0;
if (billAmount >= 5000) {
  discountPercent = 20;
} else if (billAmount >= 2000) {
  discountPercent = 15;
} else if (billAmount >= 1000) {
  discountPercent = 10;
} else if (billAmount >= 500) {
  discountPercent = 5;
} else {
  discountPercent = 0;
}
console.log(`\nDiscount slab: ${discountPercent}%`);

// 4. Nested if: check coupon first, then check bill amount inside it
let extraPercent = 0;
if (couponCode.trim().toLowerCase() === "save10") {
  if (billAmount >= 1000) {
    extraPercent = 5;
    console.log("Coupon accepted, 5% extra added");
  } else {
    console.log("Coupon needs a minimum bill of 1000");
  }
} else {
  console.log("No valid coupon applied");
}

// 5. Total discount and payable amount
const totalDiscountPercent = discountPercent + extraPercent;
const discountAmount = (billAmount * totalDiscountPercent) / 100;
const payable = billAmount - discountAmount;
console.log(`Total discount: ${totalDiscountPercent}% = ${discountAmount}`);
console.log(`Payable       : ${payable.toFixed(2)}`);

// 6. Compound conditions using && (three checks) and ||
if (billAmount >= 1000 && isRegular && totalDiscountPercent >= 10) {
  console.log("\nOffer a free screen guard");
}
if (walletBalance < 100 || !couponCode) {
  console.log("Suggest a wallet top up");
}

// 7. Falsy trap: 0 is falsy, so if (walletBalance) wrongly jumps to the else branch
if (walletBalance) {
  console.log("Wallet has funds:", walletBalance);
} else {
  console.log("This branch runs even when the balance is a real, valid 0");
}

// 8. Proper null/undefined check using strict equality
const referralCode = null;
if (referralCode === null || referralCode === undefined) {
  console.log("No referral code was given");
}

// 9. Three-branch stock warning
console.log(`\nStock warning: ${stockLeft}`);
if (stockLeft === 0) {
  console.log("Out of stock");
} else if (stockLeft < 5) {
  console.log("Low stock, reorder today");
} else {
  console.log("Stock is fine");
}
