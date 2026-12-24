// Name: Sourav | Program 7 - The receipt, written with template literals

const shopName = "Sharma Mobile Point";
const customerName = "Rohit Verma";
const itemsTotal = 995;
const gstPercent = 18;
const discountPercent = 10;

// Compare concatenation with + against a cleaner template literal
console.log("Customer: " + customerName + ", total: " + itemsTotal);
console.log(`Customer: ${customerName}, total: ${itemsTotal}`);

// Calculate GST, discount, and final payable amount
const gst = (itemsTotal * gstPercent) / 100;
const discount = (itemsTotal * discountPercent) / 100;
const payable = itemsTotal + gst - discount;

// Template literals embedding variables, calculations, .toFixed(2), ternary, and string methods
console.log(`\nGST is ${gst} and the discount is ${discount}`);
console.log(`Payable comes to ${payable.toFixed(2)} rupees`);
console.log(`Half of it is ${(payable / 2).toFixed(2)}`);
console.log(`Bill above 1000? ${payable > 1000 ? "yes" : "no"}`);
console.log(`Shop name in capitals: ${shopName.toUpperCase()}`);

// Full receipt built as a single multi-line template literal
const border = "=".repeat(36);
const dashed = "-".repeat(36);
const receipt = `
${border}
        ${shopName}
         Karol Bagh, Delhi
${border}
Customer : ${customerName}
Items    : ${itemsTotal.toFixed(2)}
GST ${gstPercent}%  : ${gst.toFixed(2)}
Discount : -${discount.toFixed(2)}
${dashed}
Payable  : ${payable.toFixed(2)}
${border}
     Thank you, visit again
`;
console.log(receipt);

// Nested template literal inside another template literal for the offer line
console.log(`Offer: ${`flat ${discountPercent}% off`} applied`);

// Backticks allow both single and double quotes with zero backslash escaping
console.log(`He said "keep the change" and she said 'thank you'`);
