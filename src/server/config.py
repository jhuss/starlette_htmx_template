import os
import pathlib
import sys

try:
    import tomllib
except ImportError:
    import tomli as tomllib

from dataclasses import dataclass

from server.logging import log

SRC_DIR_PATH = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE_DIR_PATH = SRC_DIR_PATH / "templates"
STATIC_DIR_PATH = SRC_DIR_PATH.parent / "static"
CONFIG_PATH = SRC_DIR_PATH.parent / pathlib.Path("config.toml")


def is_develop():
    return os.environ.get("DEVELOP", "false").lower() == "true"


@dataclass
class ServerConfig:
    host: str
    port: int
    workers: int


@dataclass
class ViteConfig:
    port: int
    domain: str


class Configuration(object):
    path: pathlib.Path
    server: ServerConfig
    vite: None | ViteConfig = None

    def __init__(self, path: None | pathlib.Path = None) -> None:
        if path is None:
            path = CONFIG_PATH
        self.path = path

        config = {}

        if not self.path.is_file():
            log.error(
                f"[bold red]Configuration file not found at: {self.path}[/]",
                extra={"markup": True},
            )
            sys.exit(1)

        try:
            with self.path.open("rb") as f:
                config = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            log.error(
                f"[bold red]Error decoding TOML file: {e}[/]",
                extra={"markup": True},
            )
            sys.exit(1)

        # server config
        server_config = config.get("server")

        if not server_config:
            log.error(
                "[bold red]Missing 'server' section in config.toml[/]",
                extra={"markup": True},
            )
            sys.exit(1)

        for key in ["host", "port", "workers"]:
            if key not in server_config:
                log.error(
                    f"[bold red]Missing required key '{key}' in 'server' section of config.toml[/]",
                    extra={"markup": True},
                )
                sys.exit(1)

        self.server = ServerConfig(
            server_config["host"], server_config["port"], server_config["workers"]
        )

        # vite server (only development)
        if is_develop():
            vite_config = config.get("vite", {})
            vite_port = vite_config.get("port", None)
            vite_domain = vite_config.get("domain", None)

            if not all([vite_port, vite_domain]):
                log.error(
                    "[bold red]Missing config in 'vite' section of config.toml. Vite integration may not work correctly.[/]",
                    extra={"markup": True},
                )
                sys.exit(1)

            self.vite = ViteConfig(vite_port, vite_domain)

        # check assets manifest.json
        manifest = STATIC_DIR_PATH / "client" / ".vite" / "manifest.json"
        if not is_develop() and not manifest.is_file():
            log.error(
                "[bold red]'manifest.json' with asset paths not found.[/]",
                extra={"markup": True},
            )
            sys.exit(1)
