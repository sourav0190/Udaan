// Name: Prachi | Program 5 - Assignment shortcuts and comparisons

let runningTotal = 0;
let note = "Bill";

const paid = "1200";
const due = 1200;

// Compound assignment operators update the variable in place
console.log("Start of the day        :", runningTotal);
runningTotal += 995; // Shorthand for: runningTotal = runningTotal + 995
console.log("After the accessory bill:", runningTotal);
runningTotal += 239;
console.log("After a recharge        :", runningTotal);
runningTotal -= 150;
console.log("After a return of 150   :", runningTotal);
runningTotal *= 2;
console.log("Doubled in the evening  :", runningTotal);
runningTotal /= 4;
console.log("One quarter of that     :", runningTotal);
runningTotal %= 500;
console.log("Remainder over 500      :", runningTotal);

// += also concatenates strings step by step
note += " for";
note += " Rohit";
console.log("\n+= works on strings too :", note);

// == performs type coercion before comparing; === checks BOTH value and data type (always prefer ===).
console.log('\npaid is the string "1200" and due is the number 1200');
console.log("paid ==  due   ", paid == due, " <- == converts the types first");
console.log("paid === due   ", paid === due, "<- === checks the type as well");
console.log("paid !=  due   ", paid != due);
console.log("paid !== due   ", paid !== due);

// Classic surprising results caused by loose equality (==)
console.log("\nAlways use === . Look what == allows:");
console.log("'' == 0        ", "" == 0);
console.log("'0' == 0       ", "0" == 0);
console.log("'' == '0'      ", "" == "0");
console.log("false == 0     ", false == 0);
console.log("null == 0      ", null == 0);

// Relational comparisons on numbers and strings
console.log("\nGreater and smaller");
console.log("1200 > 999     ", 1200 > 999);
console.log("1200 >= 1200   ", 1200 >= 1200);
console.log("239 < 199      ", 239 < 199);
// Strings are compared character by character by UTF-16 code unit; uppercase letters come before lowercase.
console.log("'apple' < 'banana'", "apple" < "banana", "<- strings compare letter by letter");
console.log("'Z' < 'a'         ", "Z" < "a", "<- capitals come first in the character table");
