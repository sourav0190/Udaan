// Name: Sourav | Program 3 - Everything the form sends is text

// These four came from the website form, so all of them are strings
const formAmount = "239";
const formQuantity = "3";
const formDiscount = "12.5%";
const formOffer = "";

console.log("From the form:", formAmount, formQuantity, formDiscount);
console.log("Their types  :", typeof formAmount, typeof formQuantity, typeof formDiscount);

// The + operator concatenates when either side is a string; -, *, and / convert strings to numbers first.
console.log("\nformAmount + formQuantity =", formAmount + formQuantity, " <- joined, not added");
console.log("formAmount - formQuantity =", formAmount - formQuantity);
console.log("formAmount * formQuantity =", formAmount * formQuantity);
console.log("formAmount / formQuantity =", (formAmount / formQuantity).toFixed(2));

// Convert each field properly before calculating
const amount = Number(formAmount);
const quantity = parseInt(formQuantity, 10);  // radix 10 ensures base-10 integer parsing
const discountPct = parseFloat(formDiscount); // stops reading cleanly at '%'
console.log(
  "\nAfter conversion:",
  amount + quantity,
  "and the types are",
  typeof amount,
  typeof quantity,
  typeof discountPct
);

// Compare strict Number() with lenient parseFloat()/parseInt() and edge cases
console.log("Number('12.5%') would give", Number("12.5%"), "but parseFloat gives", discountPct);
console.log("parseInt('49 rupees') =", parseInt("49 rupees", 10));
console.log("Number('') =", Number(""), "and Number(' 50 ') =", Number(" 50 "));
console.log("Number(true) =", Number(true), "Number(false) =", Number(false));

// Convert numeric total back into strings in three ways plus fixed-decimal formatting
const total = amount * quantity;
console.log("\nString(total)   =", String(total), "->", typeof String(total));
console.log("total.toString()=", total.toString(), "->", typeof total.toString());
console.log("total + ''      =", total + "", "->", typeof (total + ""));
console.log("total.toFixed(2)=", total.toFixed(2));

// The six falsy values in JavaScript
console.log("\nThe six falsy values:");
console.log("Boolean('')       ", Boolean(""));
console.log("Boolean(0)        ", Boolean(0));
console.log("Boolean(null)     ", Boolean(null));
console.log("Boolean(undefined)", Boolean(undefined));
console.log("Boolean(NaN)      ", Boolean(NaN));
console.log("Boolean(false)    ", Boolean(false));

// Non-empty string "0" is truthy; empty offer field is falsy
console.log("\nEverything else is truthy, for example Boolean('0') is", Boolean("0"));
console.log("The offer field was empty, so it is treated as", Boolean(formOffer) ? "true" : "false");
