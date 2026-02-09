from textual.app import ComposeResult
from textual.containers import Vertical, VerticalScroll
from textual.screen import ModalScreen
from textual.widgets import Button, Static


class ErrorScreen(ModalScreen[None]):
    """Modal screen that displays plugin load errors."""

    BINDINGS = [
        ("escape", "cancel", "Cancel"),
    ]
    
    DEFAULT_CSS ="""
    #error-dialog {
    width: 80%;
    height: 80%;
    padding: 2;
    background: $panel;
    border: round $error;
    }
    
    #error-title {
    text-style: bold;
    padding-bottom: 1;
    }

    #error-list {
    height: 1fr;
    }
    
    .error-entry {
    padding: 1;
    margin-bottom: 1;
    border: round $error-muted;
    }
    """
    
    def __init__(self, errors: list):
        super().__init__()
        self.errors = errors

    def compose(self) -> ComposeResult:
        with Vertical(id="error-dialog"):
            yield Static("Plugin Errors", id="error-title")

            with VerticalScroll(id="error-list"):
                if not self.errors:
                    yield Static("No plugin errors!")
                else:
                    for err in self.errors:
                        yield Static(
                            f"[bold]{err.plugin_id}[/bold]\n{err.message}",
                            classes="error-entry",
                        )

            yield Button("Close", id="close", variant="primary")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "close":
            self.dismiss()

            
    def action_cancel(self) -> None:
        self.dismiss(None)
