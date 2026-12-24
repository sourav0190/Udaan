// Name: Sourav | Program 3 - The service counter menu

const serviceCode = "REP";
const paymentMode = "UPI";
const day = 6; // 0 is Sunday
const repairType = "screen";
const codeAsNumber = 5;

// 1. switch on service code with four cases and a default
switch (serviceCode) {
  case "REC":
    console.log("Recharge counter, quick queue");
    break;
  case "SIM":
    console.log("SIM desk, collect ID proof");
    break;
  case "REP":
    console.log("Repair counter, write a job card");
    break;
  case "ACC":
    console.log("Accessories counter, shelf display");
    break;
  default:
    console.log("Unknown service code");
}

// 2. switch compares using strict equality (===), so number 5 matches 5, not "5"
switch (codeAsNumber) {
  case "5":
    console.log("\nMatched string '5'");
    break;
  case 5:
    console.log("\nswitch compares with === , so only this one matches");
    break;
  default:
    console.log("\nNo match");
}

// 3. Intentional grouping by omitting break between matching cases
switch (paymentMode) {
  case "CASH":
  case "UPI":
    console.log(`\nNo extra charge on ${paymentMode}`);
    break;
  case "CREDIT":
  case "DEBIT":
    console.log(`\nCard charge applies on ${paymentMode}`);
    break;
  default:
    console.log("\nUnknown payment mode");
}

// 4. Accidental fall-through when break is omitted from the first matching case
console.log("\nWhat happens without break:");
switch ("SIM") {
  case "SIM":
    console.log("  SIM block ran");
  case "REP":
    console.log("  and it fell into the REP block as well");
    break;
  default:
    console.log("  default ran");
}

// 5. switch (true) allows range/condition checks inside cases
switch (true) {
  case day === 0:
    console.log("\nSunday, shop closed");
    break;
  case day === 6:
    console.log("\nSaturday, extra staff on duty");
    break;
  default:
    console.log("\nNormal weekday");
}

// 6. Repair price list switch with 18% GST added
let repairCost = 0;
switch (repairType) {
  case "screen":
    repairCost = 2400;
    break;
  case "battery":
    repairCost = 1200;
    break;
  case "port":
    repairCost = 800;
    break;
  default:
    repairCost = 500;
}
console.log(`\nRepair: ${repairType} costs ${repairCost}`);
console.log(`With GST: ${(repairCost * 1.18).toFixed(2)}`);
