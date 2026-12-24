// Name: Sourav | Program 7 - The shop's own functions

// Hoisting: function declarations are moved to the top of their scope before execution,
// so addGst() can safely be called on the line BEFORE it is defined.
console.log("Called before it is declared:", addGst(1000));

// 1. Function declaration
function addGst(amount) {
  return Number((amount * 1.18).toFixed(2));
}

// 2. Function expression stored in a const (not hoisted like a declaration)
const applyDiscount = function (amount, percent) {
  return Number((amount - (amount * percent) / 100).toFixed(2));
};

// 3. One-line arrow function with an implicit return
const roundMoney = (amount) => Number(amount.toFixed(2));

// 4. Arrow function with a block body returning an aligned bill line
const billLine = (item, rate, qty) => {
  const total = rate * qty;
  return `${item.padEnd(18)}${String(rate).padStart(6)}${String(qty).padStart(4)}${total.toFixed(2).padStart(9)}`;
};

// 5. Function that prints a divider and returns nothing (implicitly returns undefined)
function printDivider(width) {
  console.log("-".repeat(width));
}

// 6. Early return inside an if — no code after a return statement executes
function deliveryCharge(distanceKm) {
  if (distanceKm <= 3) {
    return 0; // stops the function immediately for short distances
  }
  return Math.floor(distanceKm - 3) * 8;
}

// 7. Function returning an object with three summary fields
function splitBill(total, people) {
  return { each: roundMoney(total / people), total, people };
}

// 8. Missing arguments default to undefined when not passed by the caller
function greet(name, title) {
  return `Hello ${title} ${name}`;
}

// Call all functions with the required test values
console.log(`\nGST on 995    : ${addGst(995)}`);
console.log(`10% off 995   : ${applyDiscount(995, 10)}`);
console.log(`Both together : ${roundMoney(addGst(applyDiscount(995, 10)))}\n`);

printDivider(37);
console.log(billLine("Screen Guard", 99, 2));
console.log(billLine("Back Cover", 149, 1));
printDivider(37);

const dividerResult = printDivider(10);
console.log("printDivider returned:", dividerResult);

console.log(`\nDelivery for 2 km: ${deliveryCharge(2)}`);
console.log(`Delivery for 9 km: ${deliveryCharge(9)}`);

const share = splitBill(1232.5, 3);
console.log("\nSplit bill:", share);
console.log(`Each person pays: ${share.each}`);

// When the second argument is omitted, JavaScript assigns it undefined
console.log(`\nBoth given  : ${greet("Sharma", "Mr")}`);
console.log(`One missing : ${greet("Sharma")}`);
