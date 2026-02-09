from pathlib import Path
from typing import Any

from textual.app import App, ComposeResult
from textual.widgets import Static, ContentSwitcher
from textual.widget import Widget
from textual.events import Click


from termdash.config_manager import ConfigManager
from termdash.plugin_manager import PluginManager

from ui.layout import BaseLayout
from ui.navbar import NavBar
from ui.error_display import ErrorScreen


APP_NAME = "TermDash"
CONFIG_FILE = "config.toml"


class TermDash(App):
    """TermDash app that loads plugins into a persistent layout."""

    BINDINGS = [("d", "toggle_dark", "Toggle dark mode")]

    def __init__(self) -> None:
        super().__init__()
        self.cm: ConfigManager | None = None
        self.pm: PluginManager = PluginManager()
        self.config: dict[str, Any] = {}

        # plugin_id -> widget page
        self.pages: dict[str, Widget] = {}

        # plugin errors cached after load
        self.plugin_errors: list = []

    def compose(self) -> ComposeResult:
        yield BaseLayout()

    def on_mount(self) -> None:
        # Load config
        default_config = Path("assets", "default_config.toml")
        self.cm = ConfigManager(CONFIG_FILE, default_config, APP_NAME)
        self.config = self.cm.config

        # Discover plugins
        self.pm.discover()

        # Load enabled plugins
        loaded = self.pm.load_enabled(self, self.config)

        host = self.query_one("#module-host", ContentSwitcher)
        navbar = self.query_one(NavBar)

        if not loaded:
            host.mount(Static("No plugins loaded.", classes="error"))

        # Cache plugin errors
        self.plugin_errors = self.pm.get_errors()

        # Mount plugins
        for plugin_instance in loaded:
            if not isinstance(plugin_instance, Widget):
                continue

            plugin_id = plugin_instance.id or plugin_instance.__class__.__name__
            plugin_instance.id = plugin_id

            self.pages[plugin_id] = plugin_instance
            host.mount(plugin_instance)

            plugin_obj = self.pm.get_plugin(plugin_id)
            label = plugin_obj.name if plugin_obj else plugin_id
            self.call_after_refresh(navbar.add_page, plugin_id, label)

        # Set default page
        if self.pages:
            first_page = next(iter(self.pages.keys()))
            self.call_after_refresh(self._set_default_page, first_page)

        # Status bar setup
        status = self.query_one("#status", Static)
        status.can_focus = True
        status.tooltip = "Click to view plugin errors"

        if self.plugin_errors:
            status.update(f"{len(self.plugin_errors)} plugin errors found (click to view)")
            status.add_class("error")
        else:
            status.update("Loaded successfully.")

        # Print errors to stdout for dev visibility
        for err in self.plugin_errors:
            print(err.plugin_id, err.message)

            
    def on_click(self, event: Click) -> None:
        widget = event.widget

        if not isinstance(widget, Static):
            return

        if widget.id != "status":
            return

        self.push_screen(
            ErrorScreen(self.plugin_errors)
        )


    def on_button_pressed(self, event) -> None:
        if not isinstance(event.button.parent, NavBar):
            return

        button_id = event.button.id
        if not button_id:
            return

        navbar = self.query_one(NavBar)
        plugin_id = navbar.button_map.get(button_id)

        if not plugin_id:
            return

        if plugin_id not in self.pages:
            return

        host = self.query_one("#module-host", ContentSwitcher)
        host.current = plugin_id
        navbar.set_active(plugin_id)

    def _set_default_page(self, plugin_id: str) -> None:
        host = self.query_one("#module-host", ContentSwitcher)
        navbar = self.query_one(NavBar)

        host.current = plugin_id
        navbar.set_active(plugin_id)

    def action_toggle_dark(self) -> None:
        """Toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )


if __name__ == "__main__":
    TermDash().run()
