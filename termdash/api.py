from dataclasses import dataclass
from typing import Callable, Literal, Optional
from textual.widget import Widget
from textual.screen import Screen

PluginType = Literal["widget", "page"]


@dataclass
class TermDashPlugin:
    id: str
    name: str
    author: str
    description: str
    version: str
    plugin_type: PluginType
    factory: Callable[..., Widget | Screen]
    homepage: Optional[str] = None
