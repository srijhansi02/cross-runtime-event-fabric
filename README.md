# Cross-Runtime Event Fabric

This is a lightweight event-driven communication fabric designed to connect message streaming across different runtimes, specifically Node.js and Python. 

The architecture allows a Node.js service to emit events that are processed by a Python backend broker. This setup is useful for decoupled microservices, machine learning model pipelines, and real-time data handling.


## Key Features

* Multi-Runtime Integration: Native SDK support for both Node.js and Python environments.
* Decoupled Architecture: A central message broker handles event routing and delivery.
* Telemetry: Integrated monitoring modules track system event streams and broker health.
* Command Line Interface: Includes a built-in tool (fabric-cli.js) for terminal interaction and diagnostics.


## Installation

### Node.js Setup
To add the event fabric to a Node.js project, install the package from the registry:

```bash
npm install @srijhansike/sri-jhansi-event-fabric