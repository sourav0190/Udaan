// Name: Sourav | Program 11 - Cutting a string into pieces

const invoiceId = "SMP-2026-07-000472-KB";
const phone = "9876543210";
const fullName = "Rohit Verma";
const longNote = "Customer wants a screen replacement, original part only, will collect on Saturday";

// Pull all five invoice segments using slice()
console.log("Invoice id:", invoiceId);
console.log("Shop code :", invoiceId.slice(0, 3));
console.log("Year      :", invoiceId.slice(4, 8));
console.log("Month     :", invoiceId.slice(9, 11));
console.log("Serial    :", invoiceId.slice(12, 18));
console.log("Branch    :", invoiceId.slice(19));

// Negative indices: slice() counts from the end; substring() treats any negative number as 0.
console.log("\nslice with negative numbers counts from the end");
console.log("slice(-2)    :", invoiceId.slice(-2));
console.log("slice(-9,-3) :", invoiceId.slice(-9, -3));
console.log("substring does not understand negatives");
console.log("substring(-2):", invoiceId.substring(-2), "<- it treats -2 as 0");

// Reversed indices: substring() silently swaps start and end; slice() returns an empty string "".
console.log("\nAnother difference: substring swaps the numbers if they are the wrong way round");
console.log("slice(8, 4)     :", JSON.stringify(invoiceId.slice(8, 4)), "<- empty");
console.log("substring(8, 4) :", JSON.stringify(invoiceId.substring(8, 4)), "<- swapped and worked");

// Phone slicing and masked display
console.log("\nPhone number:", phone);
console.log("Operator circle code (first 4):", phone.slice(0, 4));
console.log("Last four digits              :", phone.slice(-4));
console.log("Middle part                   :", phone.slice(3, 7));
console.log("Everything except the last two:", phone.slice(0, -2));
console.log("Masked for the screen         :", phone.slice(0, 2) + "****" + phone.slice(-4));

// Split full name into first name, last name, and initials using only indexOf() and slice()
const spaceIdx = fullName.indexOf(" ");
const firstName = fullName.slice(0, spaceIdx);
const lastName = fullName.slice(spaceIdx + 1);
const initials = firstName[0] + lastName[0];
console.log("\nFull name :", fullName);
console.log("First name:", firstName);
console.log("Last name :", lastName);
console.log("Initials  :", initials);

// Truncate long note to exactly 40 characters including trailing "..."
const preview = longNote.slice(0, 37) + "...";
console.log("\nPreview:", preview);
console.log("Preview length:", preview.length);
