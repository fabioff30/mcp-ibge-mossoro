import { spawn } from "child_process";

console.log("Starting verification of MCP Mossoró Server...");

const serverProcess = spawn("node", ["build/index.js"]);

let outputData = "";
serverProcess.stderr.on("data", (data) => {
  console.log("[SERVER LOG]", data.toString().trim());
});

serverProcess.stdout.on("data", (data) => {
  outputData += data.toString();
  try {
    const response = JSON.parse(outputData.trim().split("\n").pop() || "");
    console.log("SUCCESS! Received JSON response from server:", JSON.stringify(response, null, 2));
    serverProcess.kill();
    process.exit(0);
  } catch (e) {
    // Wait for complete JSON message (since it could be buffered)
  }
});

// Send MCP initialization request
const initRequest = {
  jsonrpc: "2.0",
  id: 1,
  method: "initialize",
  params: {
    protocolVersion: "2024-11-05",
    capabilities: {},
    clientInfo: {
      name: "mcp-verifier",
      version: "1.0.0"
    }
  }
};

setTimeout(() => {
  console.log("Sending initialize request...");
  serverProcess.stdin.write(JSON.stringify(initRequest) + "\n");
}, 1000);

// Set timeout if no response
setTimeout(() => {
  console.error("Timeout: Server did not respond within 8 seconds.");
  serverProcess.kill();
  process.exit(1);
}, 8000);
