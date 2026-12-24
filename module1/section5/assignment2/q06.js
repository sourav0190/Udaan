// Name: Prachi | Program 6 - The weekly sales grid

const days = ["Mon", "Tue", "Wed"];
const counters = ["Recharge", "Repair", "Accessories"];
const sales = [
  [4200, 8600, 1900],
  [3800, 5400, 2600],
  [5100, 7200, 3300],
];

// 1. Build header row with its own loop, then print aligned table
console.log("SALES GRID");
let header = "".padEnd(8);
for (let c = 0; c < counters.length; c++) {
  header += counters[c].padStart(12);
}
console.log(header);

for (let d = 0; d < days.length; d++) {
  let row = days[d].padEnd(8);
  for (let c = 0; c < counters.length; c++) {
    row += String(sales[d][c]).padStart(12);
  }
  console.log(row);
}

// 2. Total per day (inner loop walks across a row)
console.log("\nTotal per day");
for (let d = 0; d < days.length; d++) {
  let daySum = 0;
  for (let c = 0; c < counters.length; c++) {
    daySum += sales[d][c];
  }
  console.log(`  ${days[d]}: ${daySum}`);
}

// 3. Total per counter (loops swapped: inner loop walks down the days)
console.log("\nTotal per counter");
for (let c = 0; c < counters.length; c++) {
  let counterSum = 0;
  for (let d = 0; d < days.length; d++) {
    counterSum += sales[d][c];
  }
  console.log(`  ${counters[c].padEnd(12)}: ${counterSum}`);
}

// 4. Find the single highest figure across the entire grid
let maxVal = sales[0][0];
let maxDay = days[0];
let maxCounter = counters[0];
for (let d = 0; d < days.length; d++) {
  for (let c = 0; c < counters.length; c++) {
    if (sales[d][c] > maxVal) {
      maxVal = sales[d][c];
      maxDay = days[d];
      maxCounter = counters[c];
    }
  }
}
console.log(`\nBest single figure: ${maxVal} at ${maxCounter} on ${maxDay}`);

// 5. Plain break stops ONLY the inner loop; the outer loop continues to the next day
console.log("\nbreak stops only the loop it is inside:");
for (let d = 0; d < days.length; d++) {
  for (let c = 0; c < counters.length; c++) {
    if (sales[d][c] > 5000) {
      console.log(`  ${days[d]}: found ${sales[d][c]}, stopping this row`);
      break;
    }
  }
}

// 6. A labeled break exits BOTH outer and inner loops at once
console.log("\nA label stops both loops at once:");
outer: for (let d = 0; d < days.length; d++) {
  for (let c = 0; c < counters.length; c++) {
    if (sales[d][c] > 5000) {
      console.log(`  found ${sales[d][c]} on ${days[d]}, stopping everything`);
      break outer;
    }
  }
}

// 7. Simple bar chart printed using a nested loop
console.log("\nStock bar chart");
for (let d = 0; d < days.length; d++) {
  let bar = "";
  const length = d + 3; // 3, 4, 5 hashes for Mon, Tue, Wed
  for (let k = 0; k < length; k++) {
    bar += "#";
  }
  console.log(`  ${days[d]} ${bar}`);
}
