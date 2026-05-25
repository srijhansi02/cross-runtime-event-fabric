import os
import sys
import json
import asyncio

# Ensure Windows Proactor event loop is active for Named Pipe operations
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

class EventFabricClient:
    def __init__(self, pipe_name="EventFabricCore"):
        if sys.platform == "win32":
            self.pipe_path = f"\\\\.\\pipe\\{pipe_name}"
        else:
            self.pipe_path = f"/tmp/{pipe_name}.sock"
        self.reader = None
        self.writer = None
        self.callbacks = {}

    async def connect(self):
        """Attach asynchronously to the active operating system memory channel"""
        loop = asyncio.get_running_loop()
        
        if sys.platform == "win32":
            # 🚀 WINDOWS NATIVE FIX: Use create_pipe_connection instead of open_connection
            self.reader = asyncio.StreamReader(loop=loop)
            protocol = asyncio.StreamReaderProtocol(self.reader, loop=loop)
            
            # Directly bind the protocol stream to the OS Named Pipe handle
            transport, _ = await loop.create_pipe_connection(lambda: protocol, self.pipe_path)
            self.writer = asyncio.StreamWriter(transport, protocol, self.reader, loop=loop)
        else:
            # Unix Domain Sockets handle paths perfectly out-of-the-box
            self.reader, self.writer = await asyncio.open_unix_connection(self.pipe_path)
        
        # Fire background listener task loop
        asyncio.create_task(self._listen_loop())

    def on(self, event_name, callback):
        """Register structural event trigger listeners"""
        self.callbacks[event_name] = callback

    async def _listen_loop(self):
        try:
            while True:
                data = await self.reader.readline()
                if not data:
                    break
                try:
                    message = json.loads(data.decode('utf-8').strip())
                    event = message.get("event")
                    payload = message.get("payload")
                    if event in self.callbacks:
                        if asyncio.iscoroutinefunction(self.callbacks[event]):
                            await self.callbacks[event](payload)
                        else:
                            self.callbacks[event](payload)
                except json.JSONDecodeError:
                    pass
        except asyncio.CancelledError:
            pass

    def emit_event(self, event_name, payload):
        """Package data and push to the memory stream channel"""
        packet = json.dumps({"event": event_name, "payload": payload, "timestamp": os.getpid()}) + "\n"
        self.writer.write(packet.encode('utf-8'))