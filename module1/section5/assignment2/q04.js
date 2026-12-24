// Name: Sourav | Program 4 - Counting through the day

const prices = [99, 149, 449, 239, 1200];
const items = ["Screen Guard", "Back Cover", "Fast Charger", "Recharge", "Battery"];

// 1. Classic for loop with index printing aligned lines and accumulating total
let total = 0;
for (let i = 0; i < items.length; i++) {
  total += prices[i];
  console.log(`${i + 1}. ${items[i].padEnd(14)}${String(prices[i]).padStart(5)}`);
}
console.log(`${"Total".padEnd(17)}${String(total).padStart(5)}`);

// 2. Count backwards to print the last three items, newest first
console.log("\nLast three sales, newest first:");
for (let i = items.length - 1; i >= items.length - 3; i--) {
  console.log(`  ${items[i]} at ${prices[i]}`);
}

// 3. Step by two using i += 2
console.log("\nEvery second item:");
for (let i = 0; i < items.length; i += 2) {
  console.log(`  ${items[i]}`);
}

// 4a. for...of iterates directly over array VALUES
console.log("\nfor...of gives the values:");
for (const item of items) {
  console.log(`  ${item}`);
}

// 4b. for...in iterates over array KEYS/indices — note typeof index is "string"
console.log("\nfor...in gives the positions:");
for (const idx in items) {
  console.log(`  ${idx} (${typeof idx}) -> ${items[idx]}`);
}

// 4c. entries() yields both numeric index and value together
console.log("\nBoth together with entries():");
for (const [i, item] of items.entries()) {
  console.log(`  ${i}: ${item} costs ${prices[i]}`);
}

// 5. Build a comma-separated summary string with no trailing comma
let summary = "";
for (let i = 0; i < items.length; i++) {
  summary += i === 0 ? items[i] : ", " + items[i];
}
console.log(`\nOne line summary: ${summary}`);

// 6. Print the running total after each sale
let running = 0;
console.log("\nRunning total after each sale:");
for (const price of prices) {
  running += price;
  console.log(`  +${String(price).padStart(5)} -> ${String(running).padStart(5)}`);
}

// 7. Pure counting loop with no array: 6-month EMI plan for a 12000 rupee phone
const phonePrice = 12000;
const months = 6;
console.log(`\nEMI plan for a ${phonePrice} phone over ${months} months:`);
for (let month = 1; month <= months; month++) {
  console.log(`  Month ${month}: ${(phonePrice / months).toFixed(2)}`);
}
