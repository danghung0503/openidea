#!/usr/bin/env python3
"""Generates the Material Oceanic theme + editor scheme for OpenIDEA from one palette.

Palette: Material Theme "Oceanic" variant (Mattia Astorino's Material Theme, as used by
IntelliJ's Material Theme UI). Every OpenIDEA token is set, so nothing falls back to the
built-in dark theme. Run: python3 generate.py  (writes themes/*.json)
"""
import json
from pathlib import Path

# --- Material Oceanic palette -------------------------------------------------------------
BG = "#263238"          # editor / main background
BG2 = "#32424A"         # second background (inputs, buttons)
CONTRAST = "#1E272C"    # tool windows, title bar, popups
ACTIVE = "#314549"      # hover / active
BORDER = "#2A373E"
HIGHLIGHT = "#425B67"
SELECT_BG = "#546E7A"
DISABLED = "#415967"
TEXT = "#607D8B"        # secondary text
FG = "#B0BEC5"          # UI foreground
FG_STRONG = "#EEFFFF"   # editor text / emphasis
ACCENT = "#80CBC4"      # Material teal accent
ACCENT_DARK = "#009688"
COMMENT = "#546E7A"
LINE_NO = "#37474F"

RED = "#F07178"
ERROR = "#FF5370"
ORANGE = "#F78C6C"
YELLOW = "#FFCB6B"
GREEN = "#C3E88D"
CYAN = "#89DDFF"
BLUE = "#82AAFF"
PURPLE = "#C792EA"
BROWN = "#C17E70"
WHITE = "#EEFFFF"


def a(color: str, alpha: str) -> str:
    """Appends a hex alpha to #rrggbb."""
    return color + alpha


ui = {
    "--bg-app": BG,
    "--bg-elev": CONTRAST,
    "--bg-popup": CONTRAST,
    "--bg-floating-toolbar": CONTRAST,
    "--bg-hover": ACTIVE,
    "--bg-selected": a(SELECT_BG, "70"),
    "--bg-selected-strong": SELECT_BG,
    "--bg-current-line": "#1F292E",
    "--bg-debug-line": a(YELLOW, "33"),
    "--bg-backdrop": "#00000080",
    "--bg-input": BG2,
    "--border": BORDER,
    "--border-popup": HIGHLIGHT,
    "--border-strong": HIGHLIGHT,
    "--border-window": CONTRAST,
    "--control-off": DISABLED,
    "--fg-strong": "#FFFFFF",
    "--fg-emphasis": FG_STRONG,
    "--fg": FG,
    "--fg-secondary": "#8FA4AE",
    "--fg-muted": TEXT,
    "--fg-subtle": "#566C77",
    "--fg-faint": DISABLED,
    "--fg-gutter": LINE_NO,
    "--fg-icon": FG,
    "--accent": ACCENT,
    "--link": ACCENT,
    "--link-hover": "#B2EBF2",
    "--chart-series": BLUE,
    "--danger": ERROR,
    "--warning": YELLOW,
    "--success": GREEN,
    "--db-connected": GREEN,
    "--db-connected-ring": a(GREEN, "66"),
    "--info": BLUE,
    "--vcs-modified": BLUE,
    "--vcs-added": GREEN,
    "--vcs-deleted": RED,
    "--vcs-untracked": ORANGE,
    "--vcs-ignored": TEXT,
    "--vcs-conflict": ERROR,
    "--gutter-modified": BLUE,
    "--gutter-added": GREEN,
    "--gutter-deleted": RED,
    "--diff-modified": a(BLUE, "26"),
    "--diff-inserted": a(GREEN, "26"),
    "--diff-deleted": a(RED, "26"),
    "--diff-modified-stripe": BLUE,
    "--diff-inserted-stripe": GREEN,
    "--diff-deleted-stripe": RED,
    "--diff-conflict-stripe": ERROR,
    "--shadow-popup": "0 6px 20px #00000080",
    "--shadow-dialog": "0 10px 30px #00000099",
    "--traffic-close": ERROR,
    "--traffic-close-border": RED,
    "--traffic-close-pressed": "#C2405A",
    "--traffic-glyph": BG,
    "--traffic-off": DISABLED,
    "--traffic-off-border": HIGHLIGHT,
    "--bg-stripe-tooltip": CONTRAST,
    "--fg-stripe-tooltip": FG,
    "--border-stripe-tooltip": HIGHLIGHT,
    "--shadow-stripe-tooltip": "0 4px 12px #00000080",
    "--bg-tooltip": CONTRAST,
    "--fg-tooltip": FG,
    "--border-tooltip": HIGHLIGHT,
    "--bg-control": BG2,
    "--bg-control-hover": HIGHLIGHT,
    "--bg-active": ACTIVE,
    "--bg-scrim": "#00000080",
    "--fg-on-accent": CONTRAST,
    "--shadow-tooltip": "0 4px 12px #00000080",
    "--shadow-balloon": "0 8px 24px #00000099",
    "--bg-frame": CONTRAST,
    "--bg-island": BG,
    "--bg-stripe-hover": ACTIVE,
    "--bg-stripe-selected": a(SELECT_BG, "70"),
    "--fg-stripe-selected-active": "#FFFFFF",
    "--fg-stripe-label": TEXT,
    "--bg-tab-selected": BG,
    "--border-tab-selected": ACCENT,
    "--bg-tab-selected-inactive": BG,
    "--border-tab-selected-inactive": HIGHLIGHT,
    "--bg-tab-hover": ACTIVE,
    "--border-editor-tabs": BORDER,
    "--bg-tree-selected": a(SELECT_BG, "70"),
    "--bg-tree-selected-inactive": a(SELECT_BG, "40"),
    "--bg-tree-hover": ACTIVE,
    "--bg-toolbar-hover": ACTIVE,
    "--bg-toolbar-pressed": HIGHLIGHT,
    "--bg-toolbar-selected": HIGHLIGHT,
    "--bg-toolbar-selected-hover": SELECT_BG,
    "--bg-button-primary-hover": "#A7DDD8",
    "--fg-button-primary": CONTRAST,
    "--bg-button": BG2,
    "--border-button": HIGHLIGHT,
    "--bg-field": BG2,
    "--bg-checkbox": BG2,
    "--border-checkbox": HIGHLIGHT,
    "--bg-toggle-on": ACCENT_DARK,
    "--fg-toggle-on": "#FFFFFF",
    "--bg-toggle-off": BG2,
    "--fg-toggle-off": TEXT,
    "--border-toggle": HIGHLIGHT,
    "--bg-toggle-knob": FG,
    "--focus-ring-soft": a(ACCENT, "66"),
    "--scrollbar-thumb": a(SELECT_BG, "66"),
    "--scrollbar-thumb-hover": a(SELECT_BG, "B3"),
    "--bg-search-match": a(YELLOW, "40"),
    "--bg-search-match-current": a(ORANGE, "80"),
    "--fg-search-match": "#FFFFFF",
    "--bg-dialog": CONTRAST,
    "--bg-popup-inline": CONTRAST,
    "--bg-popup-advertiser": BG,
    "--bg-feedback-info": a(BLUE, "26"),
    "--border-feedback-info": a(BLUE, "80"),
    "--bg-feedback-error": a(ERROR, "26"),
    "--border-feedback-error": a(ERROR, "80"),
    "--bg-feedback-warning": a(YELLOW, "26"),
    "--border-feedback-warning": a(YELLOW, "80"),
    "--bg-feedback-success": a(GREEN, "26"),
    "--border-feedback-success": a(GREEN, "80"),
    "--bg-counter": ACCENT_DARK,
    "--fg-counter": "#FFFFFF",
    "--bg-progress-track": BORDER,
    # Defaults in tokens.css that are fixed Darcula colours or read badly on the teal accent
    "--bg-stripe-selected-active": SELECT_BG,
    "--bg-list-match": a(YELLOW, "59"),
    "--fg-list-match": "#FFFFFF",
    "--accent-hover": "#A7DDD8",
    "--chart-series-secondary": PURPLE,
}

ansi = {
    "black": "#000000", "red": RED, "green": GREEN, "yellow": YELLOW,
    "blue": BLUE, "magenta": PURPLE, "cyan": CYAN, "white": WHITE,
    "bright-black": TEXT, "bright-red": ERROR, "bright-green": GREEN, "bright-yellow": YELLOW,
    "bright-blue": BLUE, "bright-magenta": PURPLE, "bright-cyan": CYAN, "bright-white": "#FFFFFF",
}

scheme = {
    "--syn-keyword": PURPLE,
    "--syn-string": GREEN,
    "--syn-type": YELLOW,
    # IntelliJ's Material Oceanic: interfaces are green italic, abstract classes green, type parameters orange.
    "--syn-java-interface": GREEN,
    "--syn-java-interface-italic": "italic",
    "--syn-java-abstract-class": GREEN,
    "--syn-java-type-parameter": ORANGE,
    "--syn-javascript-interface": GREEN,
    "--syn-javascript-interface-italic": "italic",
    "--syn-function": BLUE,
    "--syn-function-call": BLUE,
    "--syn-comment": COMMENT,
    "--syn-comment-style": "italic",
    "--syn-doc-comment": COMMENT,
    "--syn-doc-comment-tag": PURPLE,
    "--syn-doc-comment-tag-effect": "none",
    "--syn-doc-comment-tag-value": ORANGE,
    "--syn-doc-markup": COMMENT,
    "--syn-doc-markup-bg": "transparent",
    "--syn-docstring": GREEN,
    "--syn-annotation": PURPLE,
    "--syn-decorator": BLUE,
    "--syn-number": ORANGE,
    "--syn-punct": CYAN,
    "--syn-variable": WHITE,
    "--syn-global": WHITE,
    "--syn-namespace": YELLOW,
    "--syn-param": ORANGE,
    "--syn-property": RED,
    "--syn-constant": ORANGE,
    "--syn-python-local-variable": WHITE,
    "--syn-python-global-variable": WHITE,
    "--syn-python-instance-attribute": RED,
    "--syn-python-class-attribute": RED,
    "--syn-python-constant": ORANGE,
    "--syn-python-property": RED,
    "--syn-python-type-parameter": YELLOW,
    "--syn-python-builtin": BLUE,
    "--syn-python-predefined-definition": BLUE,
    "--syn-python-predefined-usage": RED,
    "--syn-python-fstring": GREEN,
    "--syn-python-bytes": GREEN,
    "--syn-python-docstring-tag": PURPLE,
    "--syn-python-docstring-tag-effect": "none",
    "--syn-python-docstring-keyword": ORANGE,
    "--syn-php-variable": WHITE,
    "--syn-php-function-call": BLUE,
    "--syn-builtin": BLUE,
    "--syn-self": RED,
    "--syn-keyword-arg": ORANGE,
    "--syn-predefined": PURPLE,
    "--syn-escape": CYAN,
    "--syn-regexp": CYAN,
    "--syn-tag": RED,
    "--syn-attribute": YELLOW,
    "--syn-todo": YELLOW,
    "--syn-link": ACCENT,
    "--syn-markup-heading": BLUE,
    "--syn-markup-code": GREEN,
    "--syn-invalid": ERROR,
    "--syn-inline-value": TEXT,
    "--syn-rainbow-1": YELLOW,
    "--syn-rainbow-2": PURPLE,
    "--syn-rainbow-3": BLUE,
    "--syn-rainbow-4": CYAN,
    "--syn-rainbow-5": ORANGE,
    "--syn-bracket-1": YELLOW,
    "--syn-bracket-2": PURPLE,
    "--syn-bracket-3": BLUE,
    "--fg-editor": WHITE,
    "--caret": "#FFCC00",
    "--fg-line-number": LINE_NO,
    "--fg-line-number-current": TEXT,
    "--border-gutter": BG,
    "--border-indent-guide": LINE_NO,
    "--border-indent-guide-active": SELECT_BG,
    "--border-right-margin": LINE_NO,
    "--bg-editor-selection": a(SELECT_BG, "99"),
    "--bg-editor-selection-inactive": a(SELECT_BG, "55"),
    "--fg-editor-selection": "inherit",
    "--bg-text-search-result": a(YELLOW, "40"),
    "--bg-text-search-result-current": a(ORANGE, "80"),
    "--bg-search-result": a(YELLOW, "40"),
    "--bg-matched-brace": a(ACCENT, "33"),
    "--matched-brace-weight": "700",
    "--bg-matched-tag": a(ACCENT, "33"),
    "--bg-fold-placeholder": BG2,
    "--fg-fold-placeholder": FG,
    "--fg-fold-marker": TEXT,
    "--fg-whitespace": a(SELECT_BG, "66"),
    "--fg-unused": TEXT,
    "--bg-identifier-under-caret": a(SELECT_BG, "80"),
    "--bg-identifier-under-caret-write": a(ACCENT_DARK, "66"),
    "--fg-inlay": TEXT,
    "--bg-inlay": "#2E3C43",
    "--wave-error": ERROR,
    "--wave-warning": YELLOW,
    "--editor-error-decoration": f"underline wavy {ERROR}",
    "--editor-warning-decoration": f"underline wavy {YELLOW}",
    "--editor-warning-background": "transparent",
    "--bg-breakpoint-line": a(ERROR, "26"),
    "--fg-completion-match": ACCENT,
    "--bg-editor-inline": CONTRAST,
    "--bg-editor-banner": BG2,
    "--fg-weak-warning": "#8FA4AE",
    "--fg-bulb": YELLOW,
    # Tokens newer than most theme plugins (fixed Darcula colours in tokens.css otherwise)
    "--syn-bracket-4": CYAN,
    "--syn-bracket-5": ORANGE,
    "--syn-custom-tag": CYAN,
    "--syn-go-call": BLUE,
    "--syn-go-package": YELLOW,
    "--syn-go-type": YELLOW,
    "--syn-python-annotation": YELLOW,
    "--syn-python-braces": CYAN,
    "--syn-python-brackets": CYAN,
    "--syn-python-parentheses": CYAN,
    "--syn-python-format": CYAN,
    "--syn-python-method-call": BLUE,
    "--syn-python-nested-function": BLUE,
    "--syn-shell-command": BLUE,
    "--fg-deprecated": TEXT,
    "--wave-typo": GREEN,
    "--border-doc-comment-guide": LINE_NO,
}
for name, color in ansi.items():
    scheme[f"--ansi-{name}"] = color
for name, color in ansi.items():
    scheme[f"--terminal-ansi-{name}"] = color

out = Path(__file__).parent / "themes"
out.mkdir(exist_ok=True)
(out / "material-oceanic.theme.json").write_text(
    json.dumps({"id": "material-oceanic", "name": "Material Oceanic", "kind": "dark", "tokens": ui}, indent=2) + "\n"
)
(out / "material-oceanic.scheme.json").write_text(
    json.dumps({"name": "Material Oceanic", "tokens": scheme}, indent=2) + "\n"
)
print(f"{len(ui)} UI tokens, {len(scheme)} editor tokens")
