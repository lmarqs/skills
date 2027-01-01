"""The containers' only way out: tunnels to the hosts named on the command line and to nothing else."""
import asyncio
import sys

ALLOWED = set(sys.argv[1:])


async def copy(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except ConnectionError:
        pass
    finally:
        writer.close()


async def serve(reader, writer):
    try:
        head = (await reader.readuntil(b"\r\n\r\n")).decode("latin-1")
        method, target = head.split(" ")[:2]
        host, _, port = target.rpartition(":")
        if method != "CONNECT" or host not in ALLOWED or port != "443":
            writer.write(b"HTTP/1.1 403 Forbidden\r\n\r\n")
            await writer.drain()
            return writer.close()
        remote_reader, remote_writer = await asyncio.open_connection(host, 443)
    except (OSError, ValueError, asyncio.IncompleteReadError):
        return writer.close()
    writer.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
    await asyncio.gather(copy(reader, remote_writer), copy(remote_reader, writer))


async def main():
    async with await asyncio.start_server(serve, "0.0.0.0", 3128) as server:
        await server.serve_forever()


asyncio.run(main())
