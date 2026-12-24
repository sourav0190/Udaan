// Name: Sourav | Program 12 - Dates and JSON

// A fixed date, so the output is the same every time this is run
const billedAt = new Date("2026-07-27T11:20:00");

const sale = {
  invoice: "SMP-2026-07-000472-KB",
  customer: "Rohit Verma",
  items: ["Screen Guard", "Back Cover"],
  payable: 1232.5,
  paid: true,
  coupon: null,
};

// 1. Date getters — months are 0-indexed (0 = Jan, 6 = July) and days start with Sunday = 0
console.log(`The date object : ${billedAt.toString().slice(0, 24)}`);
console.log(`getFullYear()   : ${billedAt.getFullYear()}`);
console.log(`getMonth()      : ${billedAt.getMonth()} <- months start at 0, so 6 means July`);
console.log(`getDate()       : ${billedAt.getDate()}`);
console.log(`getDay()        : ${billedAt.getDay()} <- Sunday is 0`);
console.log(`getHours()      : ${billedAt.getHours()}`);
console.log(`getMinutes()    : ${billedAt.getMinutes()}`);

// 2. Human-readable date and zero-padded HH:MM time
const DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const MONTH_NAMES = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];
const readable = `${DAY_NAMES[billedAt.getDay()]}, ${billedAt.getDate()} ${MONTH_NAMES[billedAt.getMonth()]} ${billedAt.getFullYear()}`;
const paddedTime = `${String(billedAt.getHours()).padStart(2, "0")}:${String(billedAt.getMinutes()).padStart(2, "0")}`;
console.log(`\nReadable date   : ${readable}`);
console.log(`Padded time     : ${paddedTime}`);

// 3. Built-in locale and ISO date strings
console.log(`toLocaleDateString: ${billedAt.toLocaleDateString("en-IN")}`);
console.log(`toISOString       : ${billedAt.toISOString().slice(0, 10)}`);

// 4. Date arithmetic: +6 months with setMonth(), +3 days via milliseconds
const warrantyEnd = new Date(billedAt.getTime());
warrantyEnd.setMonth(warrantyEnd.getMonth() + 6);
const pickupDue = new Date(billedAt.getTime() + 3 * 24 * 60 * 60 * 1000);
// 5. Difference in days between pickupDue and billedAt
const daysBetween = Math.round((pickupDue - billedAt) / (24 * 60 * 60 * 1000));
const isWeekend = billedAt.getDay() === 0 || billedAt.getDay() === 6;

console.log(`\nWarranty ends on  : ${warrantyEnd.toLocaleDateString("en-IN")}`);
console.log(`Repair pickup due : ${pickupDue.toLocaleDateString("en-IN")}`);
console.log(`Days in between   : ${daysBetween}`);
console.log(`Billed on a weekend: ${isWeekend}`);

// 6. JSON.stringify: compact, indented, and filtered to specific keys
const jsonText = JSON.stringify(sale);
console.log("\nJSON.stringify:");
console.log(jsonText);
console.log(`Its type: ${typeof jsonText} | length: ${jsonText.length}`);
console.log("\nWith indentation:");
console.log(JSON.stringify(sale, null, 2));
console.log("\nOnly some keys:", JSON.stringify(sale, ["invoice", "payable"]));

// 7. JSON.parse restores numbers and arrays as a brand-new object reference
const parsed = JSON.parse(jsonText);
console.log(`\nAfter JSON.parse: ${parsed.customer} paid ${parsed.payable}`);
console.log(`payable is a real number again: ${typeof parsed.payable}`);
console.log(`The items array survived      : ${Array.isArray(parsed.items)}`, parsed.items);
console.log(`Same values, different object : ${parsed.invoice === sale.invoice && parsed !== sale}`);

// 8. JSON has no Date type, so a Date serializes as an ISO string and parses back as a string.
const dateJson = JSON.stringify({ billedAt });
const parsedDate = JSON.parse(dateJson);
console.log(`\nA date turns into text: ${dateJson}`);
console.log(`After parsing it is a ${typeof parsedDate.billedAt}`);
