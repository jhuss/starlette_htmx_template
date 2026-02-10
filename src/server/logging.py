import logging

from rich.console import Console
from rich.logging import RichHandler

logging.basicConfig(
    level="NOTSET",
    format="[APP][%(levelname)s] %(message)s",
    handlers=[
        RichHandler(
            show_time=False,
            show_level=False,
            show_path=False,
            rich_tracebacks=True,
            console=Console(force_terminal=True),
        )
    ],
)

log = logging.getLogger("rich")
