// Name: Sourav | Program 8 - Looking inside a string

const customer = "Rohit Verma";
const plan = "Smart 239";

// Basic length and character indexing (0-based)
console.log("Customer name    :", customer);
console.log("Number of letters:", customer.length);
console.log("First character  :", customer[0]);
console.log("Fifth character  :", customer[4]);
console.log("Last character   :", customer[customer.length - 1]);

// charAt() uses 0-based indices; at() also accepts negative indices counting backwards from the end.
console.log("\ncharAt(0) :", customer.charAt(0));
console.log("charAt(6) :", customer.charAt(6));
console.log("at(-1)    :", customer.at(-1), " <- counting from the end");
console.log("at(-5)    :", customer.at(-5));

// Out-of-range access: [] returns undefined, whereas charAt() returns an empty string "".
console.log("Out of range with []    :", customer[50]);
console.log("Out of range with charAt:", JSON.stringify(customer.charAt(50)));

// Locate the space with indexOf() without using split()
const spaceIndex = customer.indexOf(" ");
console.log("\nThe space sits at position", spaceIndex);
console.log("Letters before the space  :", spaceIndex);
console.log("Letters after the space   :", customer.length - spaceIndex - 1);

// Convert character to UTF-16 code point and back again
const code = customer.charCodeAt(0);
console.log("\ncharCodeAt(0) of 'R'   :", code);
console.log("String.fromCharCode(82):", String.fromCharCode(code));

// Strings are immutable in JS: assigning to an index does nothing in non-strict mode.
let title = customer;
title[0] = "M"; // silently ignored because strings cannot be mutated in place
console.log("\nAfter trying title[0] = 'M':", title, "<- nothing happened");
const fixedTitle = "M" + customer.slice(1);
console.log("The right way, build a new one:", fixedTitle);
console.log("The original is still         :", customer);

// Join strings with + and .concat(), repeat divider, and check empty string length
console.log("\nWith +     :", customer + " has " + plan);
console.log("With concat:", customer.concat(" has ", plan));
console.log("Repeated   :", "-".repeat(30));
console.log("Empty string length:", "".length);
