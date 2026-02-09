from textual.containers import Horizontal
from textual.widgets import Button


class NavBar(Horizontal):
    """Simple navbar that holds page buttons."""

    DEFAULT_CSS = """
    NavBar {
    height: 3;
    background: $surface;
    padding: 0 1;
    }
    
    NavBar Button {
    margin: 0 1;
    }
    
    NavBar Button.active {
    background: $accent;
    color: $text;
    text-style: bold;
    }
    """


    def __init__(self) -> None:
        super().__init__()
        self.pages: dict[str, str] = {}        # plugin_id -> label
        self.button_map: dict[str, str] = {}   # button_id -> plugin_id

        
    def _safe_id(self, plugin_id: str) -> str:
        return plugin_id.replace(".", "-")

    
    def add_page(self, plugin_id: str, label: str) -> None:
        """Add a page button."""
        self.pages[plugin_id] = label

        safe = self._safe_id(plugin_id)
        button_id = f"page-{safe}"

        self.button_map[button_id] = plugin_id
        self.mount(Button(label, id=button_id))


    def set_active(self, plugin_id: str) -> None:
        """Mark the button for plugin_id as active."""
        
        # remove active from all buttons
        for btn in self.query(Button):
            btn.remove_class("active")

        # apply active to the selected one
        safe = self._safe_id(plugin_id)
        button_id = f"page-{safe}"

        try:
            button = self.query_one(f"#{button_id}", Button)
            button.add_class("active")
        except Exception:
            pass
