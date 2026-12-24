// Name: Prachi | Program 1 - Opening the shop for the day

const SHOP = "Sharma Mobile Point";
const GST_PERCENT = 18;
const OPENING_FLOAT = 2000;

let cashInDrawer = OPENING_FLOAT;
let billsToday = 0;
let lastCustomer; // uninitialized -> undefined

const counter = { staff: "Vikas", shift: "morning" };
let openTime = "10:00";

const formAmount = "845.35";
const formQty = "2";

// Print initial state including typeof while lastCustomer is still empty
console.log(`${SHOP} is open`);
console.log(`Cash in drawer: ${cashInDrawer} | Bills today: ${billsToday}`);
console.log(`Last customer : ${lastCustomer} -> ${typeof lastCustomer}`);

// Record the first sale using += and ++
cashInDrawer += Number(formAmount);
billsToday++;
lastCustomer = "Rohit Verma";

console.log("\nAfter the first sale");
console.log(`Cash in drawer: ${cashInDrawer.toFixed(2)} | Bills today: ${billsToday}`);
console.log(`Last customer : ${lastCustomer}`);

// const prevents reassigning the variable itself, NOT mutating properties inside an object
counter.staff = "Anjali";
console.log("\nThe object was changed:", counter);
// counter = { staff: "Other" }; // TypeError: Assignment to constant variable.

// Block scope check with let: inner openTime shadows outer openTime only inside {}
{
  const openTime = "11:00";
  console.log("\nInside the block :", openTime);
}
console.log("Outside the block:", openTime);

// Show string-concatenation trap vs proper Number() conversion
console.log(`\nform values: ${formAmount} ${formQty} -> ${typeof formAmount} ${typeof formQty}`);
console.log("Joined by mistake :", formAmount + formQty);
console.log("Converted properly:", Number(formAmount) + Number(formQty));
console.log("Rounded for display:", (Number(formAmount) * Number(formQty)).toFixed(2));

// Finish with GST calculation, comparison, and Number.isInteger() check
console.log(`\nGST on 1000 rupees: ${(1000 * GST_PERCENT) / 100}`);
console.log("Drawer above the float?", cashInDrawer > OPENING_FLOAT);
console.log("Is the drawer amount a whole number?", Number.isInteger(cashInDrawer));
