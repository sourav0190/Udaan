// Name: Prachi | Program 10 - Functions that call themselves

const PRICES = {
  "screen guard": 99,
  "back cover": 149,
  "charger": 449,
  "cable": 199,
  "earphones": 599,
};

const PACKS = {
  "Starter Pack": [["screen guard", 1], ["back cover", 1]],
  "Power Pack": [["charger", 1], ["cable", 2]],
  "Complete Kit": [["Starter Pack", 2], ["Power Pack", 1], ["earphones", 1]],
};

const emis = [2000, 2000, 2000, 2000, 2000, 2000];

// 1. Recursively compute the price of a plain item or nested pack
function packPrice(name) {
  if (name in PRICES) {
    return PRICES[name]; // BASE CASE: plain item with a direct price
  }
  let sum = 0;
  for (const [child, qty] of PACKS[name]) {
    sum += packPrice(child) * qty; // recursive case
  }
  return sum;
}

// 2. Recursively count physical items inside a pack
function pieceCount(name) {
  if (name in PRICES) {
    return 1; // BASE CASE: a single physical item
  }
  let total = 0;
  for (const [child, qty] of PACKS[name]) {
    total += pieceCount(child) * qty;
  }
  return total;
}

// 3. Print nested pack structure as an indented tree
function showTree(name, level = 0) {
  const indent = "  ".repeat(level);
  console.log(`${indent}- ${name} (${packPrice(name)})`);
  if (name in PACKS) {
    for (const [child] of PACKS[name]) {
      showTree(child, level + 1);
    }
  }
}

// 4. Print summary for all three packs and tree for Complete Kit
for (const packName of Object.keys(PACKS)) {
  console.log(
    `${packName.padEnd(14)} price ${String(packPrice(packName)).padStart(4)}   pieces ${pieceCount(packName)}`
  );
}
console.log("\nWhat is inside the Complete Kit");
showTree("Complete Kit");

// 5. Countdown with a clear base case returning early
function countdown(n) {
  if (n <= 0) {
    console.log("  Ready to hand over");
    return; // BASE CASE stops recursion
  }
  console.log(`  Packing item ${n}`);
  countdown(n - 1);
}
console.log("\nPacking countdown");
countdown(3);

// 6. Compare loop summing vs recursive summing with slice(1)
let loopSum = 0;
for (const emi of emis) {
  loopSum += emi;
}
function recursiveSum(arr) {
  if (arr.length === 0) {
    return 0; // BASE CASE: empty array sums to 0
  }
  return arr[0] + recursiveSum(arr.slice(1));
}
console.log(`\nLoop     : ${loopSum}`);
console.log(`Recursion: ${recursiveSum(emis)}`);

// 7. Guard against infinite recursion; without a base case, JS throws RangeError: Maximum call stack size exceeded.
function noStop(depth) {
  if (depth >= 5) {
    console.log("\nthis would have crashed without a limit");
    return;
  }
  noStop(depth + 1);
}
noStop(0);
