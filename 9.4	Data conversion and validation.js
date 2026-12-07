// Get incoming payload
const p = msg.payload;

// Support both raw TTN JSON and previously mapped JSON
let d;

if (p && p.uplink_message && p.uplink_message.decoded_payload) {
    d = p.uplink_message.decoded_payload;
} else if (p && typeof p === "object") {
    d = p;
} else {
    d = {};
}

// Extract sensor values
const temperature = p && p.uplink_message ? d.temperature : d.tempC ?? d.temperature;
const humidity = p && p.uplink_message ? d.humidity : d.humidityPct ?? d.humidity;
const battery = p && p.uplink_message ? d.battery : d.batteryPct ?? d.battery;
const counter = d.counter;

// Store validation errors
let errors = [];

// Check data types
if (typeof temperature !== "number" || !Number.isFinite(temperature)) {
    errors.push("Temperature must be a number");
}

if (typeof humidity !== "number" || !Number.isFinite(humidity)) {
    errors.push("Humidity must be a number");
}

if (typeof battery !== "number" || !Number.isFinite(battery)) {
    errors.push("Battery must be a number");
}

if (!Number.isInteger(counter)) {
    errors.push("Counter must be an integer");
}

// Check sensor ranges
if (typeof temperature === "number" &&
    (temperature < -40 || temperature > 85)) {
    errors.push("Temperature out of range (-40 to 85 C)");
}

if (typeof humidity === "number" &&
    (humidity < 0 || humidity > 100)) {
    errors.push("Humidity out of range (0 to 100%)");
}

if (typeof battery === "number" &&
    (battery < 0 || battery > 100)) {
    errors.push("Battery out of range (0 to 100%)");
}

if (Number.isInteger(counter) && counter < 0) {
    errors.push("Counter cannot be negative");
}

// Set validation result
msg.validation = errors.length === 0;

// Output processed data
msg.payload = {
    temperature: temperature,
    humidity: humidity,
    battery: battery,
    counter: counter,
    valid: msg.validation,
    errors: errors
};

msg.status = msg.validation ? "VALID" : "INVALID";

return msg;
