#!/usr/bin/env node

/**
 * Advanced Cross-Runtime Event Fabric CLI Executable Orchestrator
 * Distributed under the open-source MIT License
 */

const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

// Resolve absolute pathing execution structures safely
const brokerScriptPath = path.join(__dirname, '..', 'core', 'broker.py');

console.log("\n=================================================");
console.log("🛠️  CROSS-RUNTIME EVENT FABRIC CLI PLATFORM ENGINE");
console.log("=================================================");

if (!fs.existsSync(brokerScriptPath)) {
    console.error(`❌ Architecture Error: Core broker kernel script missing at: ${brokerScriptPath}`);
    process.exit(1);
}

console.log("🔄 Spawning asynchronous background OS memory channels via Python Subprocess...");

// Launch the broker server as a non-blocking background child process
const brokerProcess = spawn('python', [brokerScriptPath], {
    stdio: 'inherit' // Pipes the engine outputs directly to the active console terminal frame
});

brokerProcess.on('error', (err) => {
    console.error(`❌ Failed to initialize background memory subsystem: ${err.message}`);
});

process.on('SIGINT', () => {
    console.log("\n🛑 Terminating background IPC fabric routing mesh gracefully...");
    brokerProcess.kill();
    process.exit(0);
});