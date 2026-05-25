import os
import sys
import json
import asyncio

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

class CoreEventFabricBroker:
    def __init__(self, pipe_name="EventFabricCore"):
        if sys.platform == "win32":
            self.pipe_path = f"\\\\.\\pipe\\{pipe_name}"
        else:
            self.pipe_path = f"/tmp/{pipe_name}.sock"
        
        self.connected_clients = set()

    async def start(self):
        """Initialize the background OS kernel-level memory channel"""
        print(f"======================================================")
        print(f"🚀 INITIALIZING CROSS-RUNTIME ASYNCHRONOUS EVENT FABRIC")
        print(f"🔒 Location: {self.pipe_path}")
        print(f"======================================================")

        loop = asyncio.get_running_loop()

        if sys.platform == "win32":
            # 🚀 WINDOWS NATIVE: Use start_serving_pipe with a protocol factory
            def protocol_factory():
                return asyncio.StreamReaderProtocol(
                    asyncio.StreamReader(loop=loop), 
                    client_connected_cb=self._handle_client_connected,
                    loop=loop
                )
            
            # This allocates the pipe directly via Windows Kernel memory
            servers = await loop.start_serving_pipe(protocol_factory, self.pipe_path)
            # Keep the server block running indefinitely
            while True:
                await asyncio.sleep(3600)
        else:
            # UNIX NATIVE: Sockets handle paths perfectly
            if os.path.exists(self.pipe_path):
                os.remove(self.pipe_path)
            server = await asyncio.start_unix_server(self._handle_client_stream, path=self.pipe_path)
            async with server:
                await server.serve_forever()

    def _handle_client_connected(self, reader, writer):
        """Callback shim bridging low-level Windows pipes to our async loop"""
        asyncio.create_task(self._handle_client_stream(reader, writer))

    async def _handle_client_stream(self, reader, writer):
        """Intercepts connected client runtime channels dynamically"""
        self.connected_clients.add(writer)
        print(f"🔌 [Fabric Node] Attached new language runtime context client safely.")

        try:
            while True:
                data = await reader.readline()
                if not data:
                    break
                await self._broadcast_payload(data, sender_writer=writer)
                
        except (asyncio.IncompleteReadError, ConnectionResetError):
            pass
        except Exception as e:
            pass
        finally:
            if writer in self.connected_clients:
                self.connected_clients.remove(writer)
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass
            print(f"❌ [Fabric Node] Detached language runtime context client cleanly.")

    async def _broadcast_payload(self, raw_data_bytes, sender_writer):
        """Pipes byte streams across memory boundaries directly to listening blocks"""
        disconnected_targets = []
        
        for client in list(self.connected_clients):
            if client != sender_writer:
                try:
                    client.write(raw_data_bytes)
                    await client.drain()
                except Exception:
                    disconnected_targets.append(client)

        for client in disconnected_targets:
            if client in self.connected_clients:
                self.connected_clients.remove(client)

if __name__ == "__main__":
    broker = CoreEventFabricBroker()
    try:
        asyncio.run(broker.start())
    except KeyboardInterrupt:
        print("\n🛑 Shutting down central Event Fabric core infrastructure broker gracefully.")