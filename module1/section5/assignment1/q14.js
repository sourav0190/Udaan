// Name: Sourav | Program 14 - Quotes, slashes and line breaks

const single = 'Sharma Mobile Point';
const double = "Sharma Mobile Point";
const backtick = `Sharma Mobile Point`;

// All three quote styles produce strictly identical strings
console.log(single === double, double === backtick);

// Escape quotes matching the outer delimiter, or use backticks to avoid escaping
console.log('He said \'no warranty\' on water damage');
console.log("He said \"no warranty\" on water damage");
console.log(`He said "no warranty" and 'no exchange'`);

// Newlines (\n) in one console.log and tab-aligned (\t) mini table
console.log("\nLine one\nLine two\nLine three");
console.log("\nItem\tRate\tQty\nCover\t149\t2\nGlass\t99\t1");

// Backslash must be escaped as \\ in normal strings; String.raw keeps backslashes literal
console.log("\nFile saved to C:\\bills\\july\\invoice.txt");
console.log("Raw form:", String.raw`C:\bills\july\invoice.txt`);

// The three warranty lines built with + and \n vs a multi-line template literal
const terms =
  "1. Warranty covers manufacturing defects only.\n" +
  "2. Water damage is not covered.\n" +
  "3. Bill must be produced for any claim.";

const termsTemplate = `1. Warranty covers manufacturing defects only.
2. Water damage is not covered.
3. Bill must be produced for any claim.`;

console.log("\n" + terms);
console.log("\nSame result with backticks?", terms === termsTemplate);

// Case-sensitive equality vs lowercase comparison and localeCompare()
// localeCompare returns negative when first comes before second, positive when after, and 0 when equal.
console.log("\n'Airtel' === 'airtel'         :", "Airtel" === "airtel");
console.log("Compared after toLowerCase()  :", "Airtel".toLowerCase() === "airtel".toLowerCase());
console.log("localeCompare('Airtel','Jio') :", "Airtel".localeCompare("Jio"), "<- negative means it comes first");
console.log("localeCompare('Jio','Airtel') :", "Jio".localeCompare("Airtel"));
console.log("localeCompare('Jio','Jio')    :", "Jio".localeCompare("Jio"));

// Unicode escape for the Indian Rupee sign (U+20B9) and escape sequence length
const rupee = "\u20B9";
console.log("\nA rupee sign from its code:", rupee);
console.log("Price with the sign       :", `${rupee}995.00`);
console.log("Length of \\n is", "\n".length, "character, not two");
