// Name: Sourav | Program 10 - Searching inside the message

const sms = "Recharge of Rs 239 on Airtel 9876543210 is successful. Validity 28 days. Recharge again before 24 Aug.";
const email = "rohit.verma@gmail.com";

// Message length and position searches
console.log("Message length:", sms.length);
console.log("\nindexOf('Recharge')     :", sms.indexOf("Recharge"));
console.log("lastIndexOf('Recharge') :", sms.lastIndexOf("Recharge"));
console.log("indexOf('Jio')          :", sms.indexOf("Jio"), "  <- -1 means not found");
// Second argument tells indexOf() which character index to start searching from
console.log("indexOf('a', 10)        :", sms.indexOf("a", 10), " <- start searching from position 10");

// Boolean content and boundary checks
console.log("\nincludes('Airtel')    :", sms.includes("Airtel"));
console.log("includes('failed')    :", sms.includes("failed"));
console.log("startsWith('Recharge'):", sms.startsWith("Recharge"));
console.log("endsWith('Aug.')      :", sms.endsWith("Aug."));
console.log("startsWith('239', 15) :", sms.startsWith("239", 15));

// Old style indexOf check vs modern includes() check
console.log("\nOld style check :", sms.indexOf("Airtel") !== -1);
console.log("New style check :", sms.includes("Airtel"));

// Basic email validation using only indexOf, lastIndexOf, slice, and &&
const atPos = email.indexOf("@");
const lastAtPos = email.lastIndexOf("@");
const lastDotPos = email.lastIndexOf(".");
const hasOneAt = atPos > 0 && atPos === lastAtPos;
const dotAfterAt = lastDotPos > atPos + 1 && lastDotPos < email.length - 1;
const username = email.slice(0, atPos);
const domain = email.slice(atPos + 1);
const looksValid = hasOneAt && dotAfterAt && username.length > 0;

console.log("\nEmail         :", email);
console.log("@ is at       :", atPos);
console.log("Last dot is at:", lastDotPos);
console.log("Has one @     :", hasOneAt);
console.log("Dot after @   :", dotAfterAt);
console.log("Username part :", username);
console.log("Domain part   :", domain);
console.log("Looks valid   :", looksValid);

// Word and space counts using split(target).length - 1
const rechargeCount = sms.split("Recharge").length - 1;
const spaceCount = sms.split(" ").length - 1;
console.log("\n'Recharge' appears", rechargeCount, "times in the message");
console.log("Spaces in the message:", spaceCount);
