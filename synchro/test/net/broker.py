# lokalny broker MQTT po WebSocket (ws://127.0.0.1:18832) do testów gry online; wymaga: pip install amqtt
import asyncio,logging
from amqtt.broker import Broker
logging.basicConfig(level=logging.ERROR)
K={"listeners":{"default":{"type":"ws","bind":"127.0.0.1:18832","max_connections":200}},"sys_interval":0,"auth":{"allow-anonymous":True,"plugins":["auth_anonymous"]},"topic-check":{"enabled":False}}
async def main():
    b=Broker(K);await b.start();print("broker działa",flush=True);await asyncio.Event().wait()
asyncio.run(main())
