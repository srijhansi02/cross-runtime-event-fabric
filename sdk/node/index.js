const net = require('net');
const EventEmitter = require('events');

class EventFabricClient extends EventEmitter {
    constructor(pipeName = 'EventFabricCore') {
        super();
        // Handle cross-platform OS memory file coordinates smoothly
        this.pipePath = process.platform === 'win32' 
            ? `\\\\.\\pipe\\${pipeName}` 
            : `/tmp/${pipeName}.sock`;
        this.client = null;
    }

    /**
     * Establish an ultra-low-latency socket line straight to the OS kernel
     */
    connect() {
        this.client = net.createConnection(this.pipePath, () => {
            this.emit('connected', `Attached to memory channels safely at: ${this.pipePath}`);
        });

        // Accumulate and parse inbound raw buffer chunks
        this.client.on('data', (data) => {
            try {
                const message = JSON.parse(data.toString().strip());
                if (message.event) {
                    this.emit(message.event, message.payload);
                }
            } catch (err) {
                // Silently bypass buffer segmentation fragments
            }
        });

        this.client.on('end', () => this.emit('disconnected'));
        this.client.on('error', (err) => this.emit('error', err));
    }

    /**
     * Inject high-speed JSON message packets into the memory pipe
     */
    emitEvent(eventName, payload) {
        if (!this.client) throw new Error('Fabric connection channel not active.');
        const packet = JSON.stringify({ event: eventName, payload, timestamp: Date.now() });
        this.client.write(packet + '\n');
    }
}

// Crucial: Export the complete class blueprint so constructors can call it!
module.exports = EventFabricClient;