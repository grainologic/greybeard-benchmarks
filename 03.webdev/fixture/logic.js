// Data and pure helpers for the fleet table. No DOM in this file: it also
// runs under plain node, which is how the checks exercise it.

const SERVERS = [
  { name: "ares", region: "eu-west", uptimeDays: 412, memoryMB: 32768 },
  { name: "boreas", region: "us-east", uptimeDays: 87, memoryMB: 8192 },
  { name: "cronus", region: "ap-south", uptimeDays: 9, memoryMB: 65536 },
  { name: "dione", region: "us-east", uptimeDays: 230, memoryMB: 16384 },
  { name: "eos", region: "eu-west", uptimeDays: 156, memoryMB: 4096 },
];

function formatMemory(mb) {
  return mb >= 1024 ? `${(mb / 1024).toFixed(0)} GB` : `${mb} MB`;
}

if (typeof module !== "undefined") {
  module.exports = { SERVERS, formatMemory };
}
