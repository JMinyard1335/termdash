from textual.containers import Vertical
from textual.widgets import Header, Footer, Static, ContentSwitcher
from .navbar import NavBar


class BaseLayout(Vertical):
    """Persistent base layout for TermDash."""

    DEFAULT_CSS = """
    BaseLayout {
        height: 100%;
        width: 100%;
    }

    #module-host {
        height: 1fr;
        padding: 1;
    }

    #status {
        height: 1;
        padding: 0 1;
        color: $text-muted;
    }
    """

    def compose(self):
        yield Header(show_clock=True)
        yield NavBar()
        yield ContentSwitcher(id="module-host")
        yield Static("", id="status")
        yield Footer()
