// Name: Prachi | Program 5 - Waiting, skipping and stopping

const queue = ["Rohit", "Meena", "CANCELLED", "Salim", "Anjali", "CANCELLED", "Farhan"];
const DRAWER_LIMIT = 3000;
const sales = [845, 1200, 449, 990, 2400];

let drawer = 2000;
const lookingFor = "Salim";

// 1. while loop topping up the drawer in 400 rupee deposits until it reaches DRAWER_LIMIT
let deposits = 0;
while (drawer < DRAWER_LIMIT) {
  drawer += 400;
  deposits++;
  console.log(`Deposit ${deposits}: drawer is now ${drawer}`);
}
console.log(`Drawer reached the limit after ${deposits} deposits\n`);

// 2. do...while loop for three card machine attempts
let attempt = 1;
do {
  console.log(`Card machine attempt ${attempt}\n`);
  attempt++;
} while (attempt <= 3);

// 3. while checks the condition FIRST; do...while runs the body ONCE before checking.
const x = 100;
console.log("while with a false condition prints nothing:");
while (x < 10) {
  console.log("  never runs");
}
console.log("do...while with the same false condition:");
do {
  console.log("  printed once anyway");
} while (x < 10);

// 4. Skip CANCELLED tokens with continue and number only served customers
console.log("\nServing the queue, skipping cancelled tokens:");
let served = 0;
for (const name of queue) {
  if (name === "CANCELLED") {
    continue; // jump to the next token without incrementing served
  }
  served++;
  console.log(`  ${served}. ${name}`);
}
console.log(`Served ${served} of ${queue.length} tokens`);

// 5. Add sales until the next amount would cross DRAWER_LIMIT, then break
console.log("\nAdding up sales until the drawer limit is crossed:");
let accepted = 0;
for (const amount of sales) {
  if (accepted + amount > DRAWER_LIMIT) {
    console.log(`  ${amount} would cross the limit, stopping here`);
    break; // stop accepting further sales
  }
  accepted += amount;
  console.log(`  +${amount} -> ${accepted}`);
}
console.log(`Cash accepted: ${accepted}`);

// 6. Search loop that breaks as soon as lookingFor is found
let foundAt = -1;
for (let i = 0; i < queue.length; i++) {
  if (queue[i] === lookingFor) {
    foundAt = i;
    break; // stop searching once the target is located
  }
}
console.log(`\n${lookingFor} is at position ${foundAt} in the queue`);

// 7. while (true) loop MUST contain a break guard, otherwise it runs forever and freezes Node.js
let turns = 0;
while (true) {
  turns++;
  if (turns === 5) {
    console.log(`\nSafety break after ${turns} turns`);
    break;
  }
}
