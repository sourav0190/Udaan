// Name: Sourav | Program 13 - Breaking a line apart and putting it back

const record = "Rohit Verma|9876543210|Airtel|239|28 days";
const csvLine = "Screen Guard,99,2";
const tags = "recharge  repair  accessories";

const word = "Airtel";
const check = "level";

// Split pipe-delimited record into an array of fields
const pieces = record.split("|");
const amountNum = Number(pieces[3]);
console.log("Record         :", record);
console.log("Pieces         :", pieces);
console.log("How many fields:", pieces.length);
console.log("Name           :", pieces[0]);
console.log("Phone          :", pieces[1]);
console.log("Operator       :", pieces[2]);
console.log("Amount         :", amountNum, "->", typeof amountNum);
console.log("Validity       :", pieces[4]);

// Second argument to split() limits how many items are included in the returned array
console.log("\nOnly the first two fields:", record.split("|", 2));

// Split full name on space and build initials
const nameParts = pieces[0].split(" ");
console.log("\nName parts:", nameParts);
console.log("Initials  :", nameParts[0][0] + nameParts[1][0]);

// Split phone number into individual digit characters
const digits = pieces[1].split("");
console.log("\nEvery digit of the phone:", digits);
console.log("Digit count             :", digits.length);

// Rejoin fields with different separators and space out phone digits
console.log("\nJoined with a comma :", pieces.join(","));
console.log("Joined with a dash  :", pieces.join(" - "));
console.log("Joined with nothing :", pieces.join(""));
console.log("Phone with spaces   :", digits.join(" "));

// Parse CSV line and compute line total using a template literal
const csvParts = csvLine.split(",");
const itemRate = Number(csvParts[1]);
const itemQty = Number(csvParts[2]);
console.log("\nCSV line:", csvLine);
console.log(`${csvParts[0]} x ${itemQty} at ${itemRate} = ${itemRate * itemQty}`);

// Clean double spaces out of tag list and join cleanly with ", "
console.log("\nTags as typed :", JSON.stringify(tags));
console.log("Split on space:", tags.split(" "));
console.log("Cleaned       :", tags.replaceAll("  ", " ").split(" ").join(", "));

// Reverse a word and check whether "level" is a palindrome
const reversedWord = word.split("").reverse().join("");
const isPalindrome = check === check.split("").reverse().join("");
console.log("\nReversed:", reversedWord);
console.log(`Is '${check}' the same backwards?`, isPalindrome);
