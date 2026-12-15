# AI-NOTICE:Schema-Version=0.1
# AI-NOTICE:Copyright-Holder=Transcend Spectrum Inc.
# AI-NOTICE:License=BSD-3-Clause
# AI-NOTICE:Project=truenas-installer
# AI-NOTICE:Repository=https://github.com/pi0n00r/truenas-installer

import argparse
import asyncio
import json

from aiohttp import web

from ixhardware import parse_dmi

from .installer import Installer
from .installer_menu import InstallerMenu
from .server import InstallerRPCServer
from .server.doc import generate_api_doc


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--doc", action="store_true")
    parser.add_argument("--server", action="store_true")
    parser.add_argument("--nextcloud", action="store_true", help="Select the Nextcloud SSH profile for console installs")
    args = parser.parse_args()
    if args.nextcloud and (args.server or args.doc):
        parser.error("--nextcloud is only valid for console installs")

    with open("/etc/version") as f:
        version = f.read().strip()

    vendor = "geNASis"
    try:
        with open("/data/.vendor") as f:
            vendor = json.loads(f.read()).get("name", "geNASis")
    except Exception:
        pass

    dmi = parse_dmi()

    installer = Installer(version, dmi, vendor)

    if args.doc:
        generate_api_doc()
    elif args.server:
        rpc_server = InstallerRPCServer(installer)
        app = web.Application()
        app.router.add_routes([
            web.get("/", rpc_server.handle_http_request),
        ])
        app.on_shutdown.append(rpc_server.on_shutdown)
        web.run_app(app, port=80)
    else:
        loop = asyncio.get_event_loop()
        loop.create_task(InstallerMenu(installer, nextcloud=args.nextcloud).run())
        loop.run_forever()


if __name__ == "__main__":
    main()
