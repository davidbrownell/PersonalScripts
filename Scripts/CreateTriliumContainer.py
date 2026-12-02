# noqa: INP001
import re
import time

from pathlib import Path
from typing import Annotated

import typer

from configupdater import ConfigUpdater
from dbrownell_Common.Streams.Capabilities import Capabilities
from dbrownell_Common.Streams.DoneManager import DoneManager, Flags as DoneManagerFlags
from plumbum import local
from rich.prompt import Confirm
from rich.table import Table
from typer.core import TyperGroup


# ----------------------------------------------------------------------
class NaturalOrderGrouper(TyperGroup):  # noqa: D101
    # ----------------------------------------------------------------------
    def list_commands(self, *args, **kwargs) -> list[str]:  # noqa: ARG002, D102
        return list(self.commands.keys())  # pragma: no cover


# ----------------------------------------------------------------------
app = typer.Typer(
    cls=NaturalOrderGrouper,
    help=__doc__,
    no_args_is_help=True,
    pretty_exceptions_show_locals=False,
    pretty_exceptions_enable=False,
)

docker = local.get("docker.exe", "docker")


# ----------------------------------------------------------------------
def _ValidateName(value: str) -> str:
    # The name is used both as a directory name and as part of a docker container name, so restrict
    # it to characters valid in both. Trailing '.' is disallowed because Windows strips it from
    # directory names.
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9_.-]*[A-Za-z0-9_-])?", value):
        msg = "must start with a letter or digit, contain only letters, digits, '_', '.', or '-', and not end with '.'."
        raise typer.BadParameter(msg)

    return value


# ----------------------------------------------------------------------
@app.command("EntryPoint", no_args_is_help=True)
def EntryPoint(
    name: Annotated[
        str,
        typer.Argument(
            callback=_ValidateName,
            help="The name of this Trilium instance (e.g. 'general', 'work', 'school'). Data directories and container names will be generated based on this value.",
        ),
    ],
    local_data_dir: Annotated[
        Path,
        typer.Argument(
            file_okay=False,
            resolve_path=True,
            help="The local data directory for all Trilium instances; the data directory for this instance will be created within in based on the instance name.",
        ),
    ],
    port: Annotated[
        int,
        typer.Argument(
            min=1,
            max=65535,
            help="The port number for the Trilium instance.",
        ),
    ],
    trilium_version: Annotated[
        str,
        typer.Option("--trilium-version", help="The version of Trilium to use."),
    ] = "latest",
    yes: Annotated[  # noqa: FBT002
        bool,
        typer.Option("--yes", "-y", help="Continue without prompting for confirmation."),
    ] = False,
    verbose: Annotated[  # noqa: FBT002
        bool,
        typer.Option("--verbose", help="Write verbose information to the terminal."),
    ] = False,
    debug: Annotated[  # noqa: FBT002
        bool,
        typer.Option("--debug", help="Write debug information to the terminal."),
    ] = False,
) -> None:
    """Create a Trilium container."""

    with DoneManager.CreateCommandLine(
        flags=DoneManagerFlags.Create(verbose=verbose, debug=debug),
    ) as dm:
        # Create variables and prompt to confirm the details before proceeding
        local_data_dir /= name
        container_name = f"trilium-{name}"

        table = Table(show_header=False)
        table.add_column(style="bold")
        table.add_column()

        for label, value in [
            ("Name", name),
            ("Container Name", container_name),
            ("Data Directory", str(local_data_dir)),
            ("Port", str(port)),
            ("Trilium Version", trilium_version),
        ]:
            table.add_row(label, value)

        with dm.YieldStream() as stream:
            console = Capabilities.Get(stream).CreateRichConsole(stream)
            console.print(table)

            if not yes and not Confirm.ask("Continue?", console=console):
                return

            stream.write("\n\n")

        with dm.Nested(f"Creating '{name}'...") as create_dm:
            image_name = f"triliumnext/trilium:{trilium_version}"

            with create_dm.Nested(f"Removing existing '{container_name}' container...") as remove_dm:
                if docker.run(["container", "inspect", container_name], retcode=None)[0] == 0:
                    _RunDocker(remove_dm, "rm", "--force", container_name)

            with create_dm.Nested(f"Pulling '{image_name}'...") as pull_dm:
                _RunDocker(pull_dm, "pull", image_name)

            with create_dm.Nested(f"Creating '{container_name}' container...") as container_dm:
                _RunDocker(
                    container_dm,
                    "create",
                    "--name",
                    container_name,
                    "-p",
                    f"127.0.0.1:{port}:{port}",
                    "-v",
                    f"{local_data_dir}:/home/node/trilium-data",
                    image_name,
                )

            with create_dm.Nested(f"Starting '{container_name}' container...") as start_dm:
                _RunDocker(start_dm, "start", container_name)

            with create_dm.Nested("Updating 'config.ini'...") as config_dm:
                # The file's existence doesn't guarantee Trilium has finished writing it; stopping the
                # container ensures the read is complete and the update isn't overwritten.
                with config_dm.Nested(f"Stopping '{container_name}' container...") as stop_dm:
                    _RunDocker(stop_dm, "stop", container_name)

                config_filename = local_data_dir / "config.ini"

                # Trilium generates the file on first startup, so it may not exist yet
                deadline = time.monotonic() + 60
                while not config_filename.is_file():
                    if time.monotonic() > deadline:
                        config_dm.WriteError(f"'{config_filename}' was not created.\n")
                        config_dm.ExitOnError()

                    time.sleep(1)

                updater = ConfigUpdater()
                updater.read_string(config_filename.read_text(encoding="utf-8", newline=""))

                if not updater.has_section("Network"):
                    updater.add_section("Network")

                network = updater["Network"]
                existing_port = network.get("port")

                if existing_port is None or existing_port.value != str(port):
                    network["port"] = str(port)
                    config_filename.write_text(str(updater), encoding="utf-8", newline="")

                with config_dm.Nested(f"Starting '{container_name}' container...") as start_dm:
                    _RunDocker(start_dm, "start", container_name)

            with create_dm.Nested(f"Configuring '{container_name}' to restart automatically...") as update_dm:
                _RunDocker(update_dm, "update", "--restart", "unless-stopped", container_name)


# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
def _RunDocker(dm: DoneManager, *args: str) -> None:
    retcode, stdout, stderr = docker.run(args, retcode=None)

    if retcode != 0:
        dm.WriteError((stderr or stdout).strip())
        dm.ExitOnError()

    dm.WriteVerbose(stdout.strip())


# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
if __name__ == "__main__":
    app()  # pragma: no cover
