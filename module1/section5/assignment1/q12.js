// Name: Prachi | Program 12 - Fixing and rewriting text

const template = "Dear NAME, your recharge of Rs AMOUNT on OPERATOR is done. Thank you, NAME.";
const messyPlan = "smart  239  monthly  pack";
const price = "Rs. 1,24,999.00";

const email = "rohit.verma@gmail.com";
const note = "Screen replacment done, replacment part is original";

// replace() changes only the FIRST match; replaceAll() replaces EVERY occurrence
console.log(template.replace("NAME", "Rohit"));
console.log(template.replaceAll("NAME", "Rohit"));

// Chain replaceAll() and replace() to fill the complete SMS message
const finalMessage = template
  .replaceAll("NAME", "Rohit Verma")
  .replace("AMOUNT", "239")
  .replace("OPERATOR", "Airtel");
console.log("\nFinal message:\n" + finalMessage);

// Original template remains unchanged because strings are immutable
console.log("\nTemplate is still:", template);

// Remove double spaces using replaceAll() and show uppercase words
const cleanedPlan = messyPlan.replaceAll("  ", " ");
console.log("\nMessy plan  :", JSON.stringify(messyPlan));
console.log("One pass    :", JSON.stringify(cleanedPlan));
console.log("Words joined:", cleanedPlan.toUpperCase());

// Parse display price back to a real number and add 18% GST
const numericPrice = Number(price.replace("Rs. ", "").replaceAll(",", ""));
const withGst = Number((numericPrice * 1.18).toFixed(2));
console.log("\nPrice as shown :", price);
console.log("As a number    :", numericPrice, "->", typeof numericPrice);
console.log("With GST added :", withGst);

// Mask the middle of the email username using indexOf, slice, and repeat
const atIndex = email.indexOf("@");
const hiddenEmail = email.slice(0, 2) + "*".repeat(atIndex - 2) + email.slice(atIndex);
console.log("\nEmail hidden   :", hiddenEmail);

// Zero-pad an order ID serial using padStart()
const rawOrderId = "000472";
console.log("\nBefore: Order id:", rawOrderId);
console.log("After : Order id:", rawOrderId.padStart(9, "0"));

// Fix a repeated typo across the entire repair note
console.log("\nWith the typo :", note);
console.log("Fixed         :", note.replaceAll("replacment", "replacement"));
