const EventFabricClient = require('./sdk/node/index.js');
const { spawn } = require('child_process');
const path = require('path');

const fabricNode = new EventFabricClient();

// 1. Initialize our Node Client SDK link layer
fabricNode.connect();

fabricNode.on('connected', (msg) => {
    console.log(`\n🟢 Node.js Client Side: ${msg}`);
    console.log("🔄 Initializing background Python simulation node...");
    
    // Inline test script to verify cross-runtime events over Named Pipes
    const testPyCode = `
import asyncio
import sys
sys.path.append(r'${path.join(__dirname, 'sdk', 'python')}')
from client import EventFabricClient

async def run():
    client = EventFabricClient()
    await client.connect()
    print("🐍 Python Client Side: Attached smoothly to kernel memory channel.")
    
    # Listen for structural data frames dropped from Node.js
    client.on('compute_payload', lambda data: print(f"📥 Python Intercepted Node.js Event Payload Successfully:\\n   {data}"))
    
    await asyncio.sleep(2) # Keep pipeline loop open for the test window
    
asyncio.run(run())
`;

    const pyWorker = spawn('python', ['-c', testPyCode], { stdio: 'inherit' });
    
    // 3. Drop an event payload into the system memory channels 800ms later
    setTimeout(() => {
        console.log("⚡ Node.js Client Side: Emitting multi-runtime transactional payload data package...");
        fabricNode.emitEvent('compute_payload', { 
            metrics_id: "METRIC-2026-ALPHA", 
            value_array: [102.5, 99.4, 301.2],
            origin: "Hyderabad Hub Canvas"
        });
    }, 800);
});

fabricNode.on('error', (err) => console.error(`❌ Test Rig Node Error: ${err}`));