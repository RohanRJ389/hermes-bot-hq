"""``hermes hermes-bot-hq preview`` — a bot's rendered Home, as text.

A bot writes two JSON files and never sees the page they become. This prints
that page: the same reader and validation the desktop uses
(``dashboard/plugin_api.py``), laid out by the same rules as
``desktop/plugin.js``. It is text rather than an image so it works in a
scheduled run with the desktop closed, and for models that cannot read images.

Keep ``_layout_rows`` and ``_has_content`` in step with the page's grid and
``widgetHasContent``.
"""

from __future__ import annotations

import importlib.util
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

# Long collections are printed up to here; the page itself shows every row.
MAX_LINES = 12
MAX_TEXT = 160
# A card this many lines longer than its neighbour leaves visible blank space.
UNEVEN_LINES = 6


def _load_reader():
    path = Path(__file__).resolve().parent / "dashboard" / "plugin_api.py"
    spec = importlib.util.spec_from_file_location("hermes_bot_hq_reader", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


def run_preview(args) -> None:
    """Handler for ``hermes hermes-bot-hq preview [BOT]``."""
    from hermes_cli.profiles import get_active_profile_name

    bot = getattr(args, "bot", None) or get_active_profile_name()

    try:
        home = _load_reader().read_home(bot)
    except Exception as exc:  # noqa: BLE001 - unknown bot, bad name, unreadable profile
        print(f"Cannot preview '{bot}': {getattr(exc, 'detail', None) or exc}")
        sys.exit(1)

    print(render_home(home))

    if home["error"] or not home["has_home"]:
        sys.exit(1)


# ── Rendering ────────────────────────────────────────────────────────────────


def render_home(home: Dict[str, Any], now: Optional[datetime] = None) -> str:
    """The page for one ``read_home`` payload, as plain text."""
    now = now or datetime.now(timezone.utc)
    lines = [f"Home preview: {home['bot']}", ""]

    if home.get("error"):
        lines += [f"ERROR shown on the page: {home['error']}", ""]

    if not home.get("has_home"):
        lines.append(f"No dashboard is shown. Bot HQ reads schema.json and data.json from {home['dir']}")
        return "\n".join(lines)

    schema, data = home["schema"], home["data"]

    if schema["title"]:
        lines.append(f"# {_short(schema['title'])}")
    if schema["subtitle"]:
        lines.append(_short(schema["subtitle"]))

    lines.append(_updated_line(home, now))

    if schema["toolbar"]:
        lines.append("Toolbar: " + _buttons(schema["toolbar"]))
    if schema["composer"]:
        lines.append("Prompt box: shown")

    notes: List[str] = []

    if not schema["widgets"]:
        notes.append("There are no cards on this page.")

    for number, row in enumerate(_layout_rows(schema["widgets"]), start=1):
        lines += ["", f"--- Row {number} ---"]
        heights = []

        for index, widget in enumerate(row):
            side = "full width" if widget["width"] == "full" else ("left half", "right half")[index]
            body = _card(widget, data["widgets"].get(widget["id"]), now)
            heights.append(_height(widget, body))
            lines.append(f"[{side}] {widget['title'] or widget['id']} ({widget['type'] or 'no type'})")
            lines += [f"  {line}" for line in _limit(body)]

            if widget["supported"] and not _has_content(widget, data["widgets"].get(widget["id"])):
                notes.append(f"'{widget['id']}' is empty.")

            blank = _blank_items(widget, data["widgets"].get(widget["id"]))

            if blank:
                field = {"kpi": "value", "alerts": "message"}.get(widget["type"], "title")
                notes.append(f"'{widget['id']}' has {blank} blank {'line' if blank == 1 else 'lines'}: no '{field}'.")

        if len(row) == 1 and row[0]["width"] != "full":
            lines.append("[right half] (blank space)")
            notes.append(
                f"'{row[0]['id']}' is alone in row {number}, so the right half is blank. "
                "Pair it with another half-width card or make it full."
            )
        elif len(row) == 2 and abs(heights[0] - heights[1]) >= UNEVEN_LINES:
            shorter = row[heights.index(min(heights))]["id"]
            notes.append(f"Row {number} is uneven: '{shorter}' is much shorter than the card beside it.")

    notes += home.get("warnings") or []

    if data["stale"]:
        notes.append("The page is flagged Stale: updated_at is older than stale_after_minutes.")

    lines += ["", "--- Check ---"]
    lines += [f"- {_short(note, 300)}" for note in notes] or ["- No problems found."]
    lines += [
        "",
        "Two columns as on a desktop window; a narrow window stacks every card. "
        "Colours, spacing, text wrapping and the Routines list are not shown.",
    ]

    return "\n".join(lines)


def _layout_rows(widgets: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
    """Group cards into the rows of the page's two-column grid."""
    rows: List[List[Dict[str, Any]]] = []
    open_row = False

    for widget in widgets:
        if widget["width"] == "full":
            rows.append([widget])
            open_row = False
        elif open_row:
            rows[-1].append(widget)
            open_row = False
        else:
            rows.append([widget])
            open_row = True

    return rows


def _has_content(widget: Dict[str, Any], payload: Optional[Dict[str, Any]]) -> bool:
    kind = widget["type"]

    if kind == "buttons":
        return bool(widget.get("buttons"))
    if not payload:
        return False
    if kind == "markdown":
        return bool(str(payload.get("text") or "").strip())
    if kind == "table":
        return bool(payload.get("rows"))
    if kind == "timeseries":
        return any(len(entry.get("points") or []) >= 2 for entry in payload.get("series") or [])

    return bool(payload.get("items"))


def _blank_items(widget: Dict[str, Any], payload: Optional[Dict[str, Any]]) -> int:
    """Items the page draws with nothing where their main text goes."""
    field = {"kpi": "value", "list": "title", "alerts": "message", "sources": "title"}.get(widget["type"])

    if not field or not payload:
        return 0

    return sum(1 for item in payload.get("items") or [] if not str(item.get(field) or "").strip())


def _card(widget: Dict[str, Any], payload: Optional[Dict[str, Any]], now: datetime) -> List[str]:
    if not widget["supported"]:
        return ["(skipped: this widget type is not in the Home vocabulary)"]
    if not _has_content(widget, payload):
        return [f"({_short(widget['empty']) or 'no data yet'})"]

    kind = widget["type"]
    payload = payload or {}

    if kind == "buttons":
        return [_buttons(widget["buttons"])]
    if kind == "markdown":
        return [_short(line) for line in payload["text"].splitlines() if line.strip()]
    if kind == "table":
        table = [payload["columns"], *payload["rows"]] if payload["columns"] else payload["rows"]
        return [" | ".join(_short(cell, 40) for cell in row) for row in table]
    if kind == "timeseries":
        return [_series(entry, index) for index, entry in enumerate(payload["series"]) if len(entry["points"]) >= 2]

    return [_item(kind, item, widget, now) for item in payload["items"]]


def _height(widget: Dict[str, Any], body: List[str]) -> int:
    """Rough card height in lines. The page lays KPIs out three to a line."""
    return -(-len(body) // 3) if widget["type"] == "kpi" else len(body)


def _item(kind: str, item: Dict[str, Any], widget: Dict[str, Any], now: datetime) -> str:
    if kind == "kpi":
        delta = f" ({_short(item['delta'], 40)})" if item.get("delta") else ""
        return f"{_short(item.get('label'), 60)}: {_short(item.get('value'), 60)}{delta}{_tag(item.get('tone'))}"

    if kind == "sources":
        age = _ago(item.get("fetched_at"), now)
        return f"{_short(item.get('title'))}{' (link)' if item.get('url') else ''}{f' - {age}' if age else ''}"

    text = _short(item.get("message") if kind == "alerts" else item.get("title"))
    detail = f" - {_short(item['detail'])}" if item.get("detail") else ""
    link = " (link)" if item.get("url") else ""
    declared = {button["id"]: button for button in widget.get("buttons") or []}
    buttons = [declared[key] for key in item.get("buttons") or [] if key in declared]
    tag = _tag(item.get("level") if kind == "alerts" else item.get("tone"))

    return f"* {text}{link}{detail}{tag}{'  ' + _buttons(buttons) if buttons else ''}"


def _series(entry: Dict[str, Any], index: int) -> str:
    values = [point[1] for point in entry["points"]]
    label = _short(entry.get("label"), 60) or f"series {index + 1}"

    return (
        f"{label}: line of {len(values)} points, "
        f"from {values[0]:g} to {values[-1]:g} (low {min(values):g}, high {max(values):g})"
    )


def _limit(body: List[str]) -> List[str]:
    hidden = len(body) - MAX_LINES

    return body[:MAX_LINES] + ([f"... and {hidden} more, all shown on the page"] if hidden > 0 else [])


def _buttons(buttons: List[Dict[str, Any]]) -> str:
    return " ".join(f"[{_short(button['label'], 60)}{'*' if button.get('primary') else ''}]" for button in buttons)


def _tag(value: Optional[str]) -> str:
    return f" <{value}>" if value and value != "neutral" else ""


def _short(value: Any, limit: int = MAX_TEXT) -> str:
    text = " ".join(str("" if value is None else value).split())

    return text if len(text) <= limit else text[: limit - 3] + "..."


def _updated_line(home: Dict[str, Any], now: datetime) -> str:
    data = home["data"]
    parts = []
    age = _ago(home.get("updated_at"), now)

    if age:
        parts.append(f"updated {age}")
    if data["stale"]:
        parts.append("stale")
    if data["note"]:
        parts.append(_short(data["note"], 300))

    pending = len(home.get("pending_actions") or [])

    if pending:
        parts.append(f"{pending} {'click' if pending == 1 else 'clicks'} not yet seen by the bot")

    return " · ".join(parts)


def _ago(value: Any, now: datetime) -> str:
    if not value:
        return ""

    try:
        stamp = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return ""

    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)

    minutes = int((now - stamp).total_seconds() // 60)

    if minutes < 0:
        return "in the future"
    if minutes < 60:
        return f"{minutes}m ago"
    if minutes < 48 * 60:
        return f"{minutes // 60}h ago"

    return f"{minutes // (24 * 60)}d ago"
