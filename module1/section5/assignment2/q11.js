// Name: Prachi | Program 11 - Math and Number

const payable = 1232.567;
const distanceKm = 7.4;
const itemsPerBox = 6;
const itemsToPack = 47;

const bigAmount = 124999.5;
// The day's sales for the max/min lines: 845, 1200, 449, 990
const daySales = [845, 1200, 449, 990];

// 1. Rounding methods; for negative numbers, trunc() drops decimals toward 0 while floor() rounds DOWN to -5.
console.log(`Math.round(${payable}) : ${Math.round(payable)}`);
console.log(`Math.floor(${payable}) : ${Math.floor(payable)}`);
console.log(`Math.ceil(${payable})  : ${Math.ceil(payable)}`);
console.log(`Math.trunc(-4.7)     : ${Math.trunc(-4.7)} <- cuts the decimal off`);
console.log(`Math.floor(-4.7)     : ${Math.floor(-4.7)} <- goes down, which is lower`);

// 2. Box packing with ceil, floor, and modulo (%)
console.log(`\nBoxes needed for ${itemsToPack} items: ${Math.ceil(itemsToPack / itemsPerBox)}`);
console.log(`Full boxes only          : ${Math.floor(itemsToPack / itemsPerBox)}`);
console.log(`Items left over          : ${itemsToPack % itemsPerBox}`);

// 3. Common Math utility methods
console.log(`\nMath.max of the day's sales: ${Math.max(...daySales)}`);
console.log(`Math.min of the day's sales: ${Math.min(...daySales)}`);
console.log(`Math.abs(-250)             : ${Math.abs(-250)}`);
console.log(`Math.sqrt(144)             : ${Math.sqrt(144)}`);
console.log(`Math.pow(2, 10)            : ${Math.pow(2, 10)}`);
console.log(`Math.sign(-45)             : ${Math.sign(-45)}`);

// 4. Three ways to round money — store the numeric result (not the toFixed string) in a database.
const roundedNum = Math.round(payable * 100) / 100;
const fixedStr = payable.toFixed(2);
const fixedNum = Number(fixedStr);
console.log(`\nMoney rounded to paise: ${roundedNum} -> ${typeof roundedNum}`);
console.log(`toFixed(2) gives      : ${fixedStr} -> ${typeof fixedStr}`);
console.log(`Number(toFixed(2))    : ${fixedNum} -> ${typeof fixedNum}`);

// 5. Random queue token between 1 and 100 (only verify range since value changes each run)
const randVal = Math.random();
const token = Math.floor(randVal * 100) + 1;
console.log(`\nA random token between 1 and 100: ${token >= 1 && token <= 100 ? "in range" : "out of range"}`);
console.log(`Math.random() is always below 1 : ${randVal < 1}`);

// 6. Number static checks and parsers
console.log(`\nNumber.isInteger(${payable}): ${Number.isInteger(payable)}`);
console.log(`Number.isInteger(1232)    : ${Number.isInteger(1232)}`);
console.log(`Number.isFinite(1/0)      : ${Number.isFinite(1 / 0)}`);
console.log(`Number.isNaN(Number('ab')): ${Number.isNaN(Number("ab"))}`);
console.log(`Number.parseFloat('7.4km'): ${Number.parseFloat("7.4km")}`);
console.log(`Number.parseInt('47 pcs') : ${Number.parseInt("47 pcs", 10)}`);

// 7. Number formatting including Indian grouping, INR currency, and precision
console.log(`\nPlain           : ${bigAmount}`);
console.log(`toFixed(2)      : ${bigAmount.toFixed(2)}`);
console.log(`Indian grouping : ${bigAmount.toLocaleString("en-IN")}`);
console.log(`As rupees       : ${bigAmount.toLocaleString("en-IN", { style: "currency", currency: "INR" })}`);
console.log(`toPrecision(4)  : ${bigAmount.toPrecision(4)}`);

// Delivery fee for distanceKm (free within 3 km, Rs 8 per completed extra km)
const deliveryFee = distanceKm <= 3 ? 0 : Math.floor(distanceKm - 3) * 8;
console.log(`\nDelivery for ${distanceKm} km: ${deliveryFee}`);
