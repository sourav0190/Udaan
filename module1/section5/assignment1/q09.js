// Name: Prachi | Program 9 - Cleaning up what the customer typed

const typedName = "  rOHIT   vERMA  ";
const typedCity = "karol bagh";
const invoiceNumber = "47";
const itemName = "Tempered Glass";
const price = 99;

// JSON.stringify reveals leading and trailing spaces clearly
console.log("As typed    :", JSON.stringify(typedName));
console.log("trim()      :", JSON.stringify(typedName.trim()));
console.log("trimStart() :", JSON.stringify(typedName.trimStart()));
console.log("trimEnd()   :", JSON.stringify(typedName.trimEnd()));

// Standard case conversions on the trimmed name
const trimmed = typedName.trim();
console.log("\ntoUpperCase():", trimmed.toUpperCase());
console.log("toLowerCase():", trimmed.toLowerCase());

// Build Title Case using only indexOf, slice, toUpperCase, toLowerCase, and +
const lowerName = trimmed.toLowerCase();
const firstSpace = lowerName.indexOf(" ");
const firstWord = lowerName[0].toUpperCase() + lowerName.slice(1, firstSpace);
const restTrimmed = lowerName.slice(firstSpace).trimStart();
const lastWord = restTrimmed[0].toUpperCase() + restTrimmed.slice(1);
const titleName = firstWord + " " + lastWord;

// Capitalize the first letter of the city string
const titleCity = typedCity[0].toUpperCase() + typedCity.slice(1);

console.log("Title case   :", titleName);
console.log("City in title:", titleCity);

// Zero-padded invoice serials and masked card number using padStart
console.log("\nInvoice number :", "INV-" + invoiceNumber.padStart(5, "0"));
console.log("Another one    :", "INV-" + "308".padStart(5, "0"));
console.log("Card number    :", "1234".padStart(16, "*"));

// Three-line receipt aligned using padEnd() and padStart()
const coverPrice = 149;
const chargerPrice = 449;
const total = price + coverPrice + chargerPrice;

console.log("\nA receipt line built with padEnd and padStart:");
console.log(itemName.padEnd(20, ".") + String(price).padStart(8, " "));
console.log("Screen Guard".padEnd(20, ".") + String(coverPrice).padStart(8, " "));
console.log("Charger".padEnd(20, ".") + String(chargerPrice).padStart(8, " "));
console.log("=".repeat(28));
console.log("TOTAL".padEnd(20, " ") + String(total).padStart(8, " "));

// Repeating strings and two-character divider patterns
console.log("\nrepeat(3) :", "ha".repeat(3));
console.log("A divider :", "*-".repeat(14));
