// Name: Sourav | Program 1 - The first script for the shop

const SHOP_NAME = "Sharma Mobile Point";
const CITY = "Karol Bagh, Delhi";
const GST_PERCENT = 18;

// let is for things that do change
let customerName = "Rohit";
let rechargeAmount = 239;
let isPaid = false;

const simPrice = 49, screenGuard = 99, cover = 149;

// Joining strings with + gives exact control over spacing
console.log("Welcome to " + SHOP_NAME);
console.log("Location: " + CITY);
// Passing comma-separated arguments automatically inserts a single space between them
console.log("Customer:", customerName, "| Recharge:", rechargeAmount, "| Paid:", isPaid);

// Update the mutable let variables
customerName = "Rohit Verma";
rechargeAmount = 299;
isPaid = true;

console.log("\nAfter the update");
console.log("Customer:", customerName, "| Recharge:", rechargeAmount, "| Paid:", isPaid);

// Attempting to reassign a const throws: TypeError: Assignment to constant variable.
// SHOP_NAME = "Other Mobile Shop";

// Block scope check with let: inner counterStaff shadows outer counterStaff only inside {}
const counterStaff = "Vikas";
{
  const counterStaff = "Anjali";
  console.log("\nInside the block, counterStaff is", counterStaff);
}
console.log("Outside the block, counterStaff is", counterStaff);

// var ignores block scope and leaks outside {}. That is why modern JS avoids var in favor of let/const.
{
  var leakedValue = "I escaped the block";
}
console.log("var leaked out:", leakedValue);

// Uninitialized variable holds undefined of type undefined
let pendingOrder;
console.log("\nDeclared but not given a value:", pendingOrder, "of type", typeof pendingOrder);

// Multiple values declared in one statement (note: GST_PERCENT is constant, shown here as unmutated config)
console.log("\nMultiple values in one statement:");
console.log(simPrice, screenGuard, cover);
console.log("Total accessories:", simPrice + screenGuard + cover);
