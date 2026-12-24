// Name: Sourav | Program 15 - The complete counter slip

// ---- exactly what the website form sends, all of it text ----
const formName = "   rohit   verma  ";
const formPhone = " +91 98765 43210 ";
const formItems = "Tempered Glass,99,2|Back Cover,149,1|Fast Charger,449,1";
const formPaidWith = "";
const formCoupon = "SAVE10";
const formSerial = "472";

const SHOP = "Sharma Mobile Point";
const BRANCH = "KB";
const GST_PERCENT = 18;
const COUPON_PERCENT = 10;
const LOYALTY_LIMIT = 1000;

// 1. Clean the customer name (trim, collapse extra spaces, Title Case)
const cleanNameRaw = formName.trim().replaceAll("   ", " ").toLowerCase();
const nameSpace = cleanNameRaw.indexOf(" ");
const firstName = cleanNameRaw[0].toUpperCase() + cleanNameRaw.slice(1, nameSpace);
const lastRaw = cleanNameRaw.slice(nameSpace + 1).trimStart();
const lastName = lastRaw[0].toUpperCase() + lastRaw.slice(1);
const customerName = `${firstName} ${lastName}`;

// 2. Clean, validate, and mask the phone number
const cleanPhone = formPhone.trim().replace("+91", "").replaceAll(" ", "");
const isValidPhone = cleanPhone.length === 10;
const maskedPhone = cleanPhone.slice(0, 2) + "****" + cleanPhone.slice(-4);

// 3. Parse all three items using split() (no loops or functions)
const itemRows = formItems.split("|");
const row1 = itemRows[0].split(",");
const row2 = itemRows[1].split(",");
const row3 = itemRows[2].split(",");

const rate1 = Number(row1[1]), qty1 = Number(row1[2]), amt1 = rate1 * qty1;
const rate2 = Number(row2[1]), qty2 = Number(row2[2]), amt2 = rate2 * qty2;
const rate3 = Number(row3[1]), qty3 = Number(row3[2]), amt3 = rate3 * qty3;
const itemsTotal = amt1 + amt2 + amt3;

// 4. Calculate coupon discount, taxable amount, GST, payable, payment mode, tier, and delivery
const couponMatches = formCoupon.trim().toUpperCase() === "SAVE10";
const discount = couponMatches ? (itemsTotal * COUPON_PERCENT) / 100 : 0;
const taxable = itemsTotal - discount;
const gst = (taxable * GST_PERCENT) / 100;
const payable = taxable + gst;

const paidWith = formPaidWith || "Cash"; // Default empty payment field to "Cash"
const tier = payable >= 2000 ? "Gold" : payable >= LOYALTY_LIMIT ? "Silver" : "Bronze";
const freeDelivery = payable >= LOYALTY_LIMIT ? "yes" : "no";

// 5. Build standardized invoice number using padStart()
const invoiceNumber = `SMP-2026-07-${formSerial.padStart(6, "0")}-${BRANCH}`;

// 6. Format and print the counter slip with repeat(), padEnd(), and padStart()
const eqBorder = "=".repeat(38);
const dashBorder = "-".repeat(38);

const slip = `${eqBorder}
         ${SHOP.toUpperCase()}
          Karol Bagh, Delhi
${eqBorder}
Invoice : ${invoiceNumber}
Customer: ${customerName}
Phone   : ${maskedPhone}   valid: ${isValidPhone ? "yes" : "no"}
${dashBorder}
${"ITEM".padEnd(18)}${"RATE".padStart(6)}${"QTY".padStart(5)}${"AMOUNT".padStart(9)}
${dashBorder}
${row1[0].padEnd(18)}${String(rate1).padStart(6)}${String(qty1).padStart(5)}${amt1.toFixed(2).padStart(9)}
${row2[0].padEnd(18)}${String(rate2).padStart(6)}${String(qty2).padStart(5)}${amt2.toFixed(2).padStart(9)}
${row3[0].padEnd(18)}${String(rate3).padStart(6)}${String(qty3).padStart(5)}${amt3.toFixed(2).padStart(9)}
${dashBorder}
${"Items total".padEnd(29)}${itemsTotal.toFixed(2).padStart(9)}
${`Coupon ${formCoupon.trim().toUpperCase()} (${COUPON_PERCENT}%)`.padEnd(29)}${("-" + discount.toFixed(2)).padStart(9)}
${`GST ${GST_PERCENT}%`.padEnd(29)}${gst.toFixed(2).padStart(9)}
${eqBorder}
${"PAYABLE".padEnd(29)}${payable.toFixed(2).padStart(9)}
${eqBorder}
Paid with: ${paidWith}   Tier: ${tier}   Free delivery: ${freeDelivery}`;

console.log(slip);

// 7. Build the SMS from a placeholder template using chained replace() calls
const smsTemplate = "Dear FIRST, your bill of Rs AMOUNT at SHOP is paid. Invoice INVOICE. Thank you.";
const sms = smsTemplate
  .replace("FIRST", firstName)
  .replace("AMOUNT", payable.toFixed(2))
  .replace("SHOP", SHOP)
  .replace("INVOICE", invoiceNumber);

console.log(`\nSMS to ${maskedPhone}:`);
console.log(sms);
console.log(`Characters used: ${sms.length} of 160`);
console.log(`Fits in one SMS: ${sms.length <= 160 ? "yes" : "no"}`);
