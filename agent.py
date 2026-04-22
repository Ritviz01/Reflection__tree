"""
The Daily Reflection Tree — CLI Agent
DeepThought Fellowship Assignment

Loads reflection-tree.json and walks the employee through
a fully deterministic reflection session. No LLM at runtime.
"""

import json
import os
import sys
import time
import re
from collections import defaultdict

# ── Paths ────────────────────────────────────────────────────────────────────
TREE_PATH = os.path.join(os.path.dirname(__file__), "reflection-tree.json")

# ── ANSI colours (graceful fallback on Windows) ───────────────────────────────
def supports_color():
    return hasattr(sys.stdout, "isatty") and sys.stdout.isatty()

USE_COLOR = supports_color()

def c(text, code):
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text

DIM    = lambda t: c(t, "2")
BOLD   = lambda t: c(t, "1")
CYAN   = lambda t: c(t, "36")
GREEN  = lambda t: c(t, "32")
YELLOW = lambda t: c(t, "33")
ITALIC = lambda t: c(t, "3")


# ── State ─────────────────────────────────────────────────────────────────────
class SessionState:
    def __init__(self):
        self.answers = {}          # node_id -> selected option string
        self.signals = defaultdict(int)  # "axis1:internal" -> count

    def record(self, node_id, answer, signal):
        self.answers[node_id] = answer
        if signal:
            self.signals[signal] += 1

    def dominant(self, axis, pole_a, pole_b):
        """Return the dominant pole label for an axis."""
        a = self.signals.get(f"{axis}:{pole_a}", 0)
        b = self.signals.get(f"{axis}:{pole_b}", 0)
        return pole_a if a >= b else pole_b

    def interpolate(self, text):
        """Replace {node_id.answer} and {axis.dominant} placeholders."""
        # {node_id.answer}
        def replace_answer(m):
            node_id = m.group(1)
            return self.answers.get(node_id, "…")

        text = re.sub(r"\{(\w+)\.answer\}", replace_answer, text)

        # {axisN.dominant} — used in summary nodes
        axis_map = {
            "axis1": ("internal", "external"),
            "axis2": ("contribution", "entitlement"),
            "axis3": ("altrocentric", "self"),
        }
        for axis, (a, b) in axis_map.items():
            dom = self.dominant(axis, a, b)
            text = text.replace(f"{{{axis}.dominant}}", dom)

        return text


# ── Tree loading ──────────────────────────────────────────────────────────────
def load_tree(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return {node["id"]: node for node in data["nodes"]}


# ── Routing helpers ───────────────────────────────────────────────────────────
def resolve_question_route(node, answer):
    """Given a question node and the chosen answer, return the next node id."""
    for route in node.get("routes", []):
        if answer in route.get("when", []):
            return route["goto"]
    # fallback: use 'next' field
    return node.get("next")


def resolve_decision_route(node, state):
    """Evaluate routing conditions in a decision node."""
    for route in node.get("routes", []):
        cond = route.get("condition", "")

        # Pattern: answer=NODE_ID:VALUE
        m = re.match(r"answer=(\w+):(.+)", cond)
        if m:
            node_id, value = m.group(1), m.group(2)
            if state.answers.get(node_id) == value:
                return route["goto"]

        # Pattern: axis:pole >= axis:pole  (signal comparison)
        m = re.match(r"(\w+:\w+)\s*>=\s*(\w+:\w+)", cond)
        if m:
            left, right = m.group(1), m.group(2)
            if state.signals.get(left, 0) >= state.signals.get(right, 0):
                return route["goto"]

        m = re.match(r"(\w+:\w+)\s*>\s*(\w+:\w+)", cond)
        if m:
            left, right = m.group(1), m.group(2)
            if state.signals.get(left, 0) > state.signals.get(right, 0):
                return route["goto"]

    return node.get("next")


# ── Display helpers ────────────────────────────────────────────────────────────
def print_divider():
    print(DIM("─" * 60))

def print_blank():
    print()

def slow_print(text, delay=0.018):
    """Print character by character for a more natural feel."""
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def wait_for_enter(prompt="  Press Enter to continue…"):
    print(DIM(prompt))
    input()


# ── Node renderers ─────────────────────────────────────────────────────────────
def render_start(node, state):
    print_blank()
    print_divider()
    print(BOLD(CYAN("  🌙  Daily Reflection")))
    print_divider()
    print_blank()
    slow_print(f"  {state.interpolate(node['text'])}")
    print_blank()
    wait_for_enter()
    return node.get("next")


def render_question(node, state):
    print_blank()
    print_divider()
    question = state.interpolate(node["text"])
    print(BOLD(f"  {question}"))
    print_blank()

    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {YELLOW(str(i) + '.')} {opt}")

    print_blank()

    while True:
        raw = input(DIM("  Your answer (enter a number): ")).strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            chosen = options[int(raw) - 1]
            state.record(node["id"], chosen, node.get("signal"))
            print(DIM(f"\n  ✓ You chose: {chosen}"))
            time.sleep(0.5)
            return resolve_question_route(node, chosen)
        else:
            print(DIM(f"  Please enter a number between 1 and {len(options)}."))


def render_reflection(node, state):
    print_blank()
    print_divider()
    print(GREEN(BOLD("  💬  Reflection")))
    print_blank()
    text = state.interpolate(node["text"])
    # word-wrap at 58 chars
    words = text.split()
    line = "  "
    for word in words:
        if len(line) + len(word) + 1 > 60:
            slow_print(line, delay=0.012)
            line = "  " + word + " "
        else:
            line += word + " "
    if line.strip():
        slow_print(line.rstrip(), delay=0.012)

    if node.get("signal"):
        state.signals[node["signal"]] += 1  # count the reflection node signal too

    print_blank()
    wait_for_enter()
    return node.get("next")


def render_bridge(node, state):
    print_blank()
    print(DIM(f"  ── {state.interpolate(node['text'])} ──"))
    time.sleep(1.2)
    return node.get("next")


def render_decision(node, state):
    # Invisible to the user — just resolve and return
    return resolve_decision_route(node, state)


def render_summary(node, state):
    print_blank()
    print_divider()
    print(BOLD(CYAN("  📋  Today's Reflection Summary")))
    print_divider()
    print_blank()

    text = state.interpolate(node["text"])
    paragraphs = text.split("\n\n")
    for para in paragraphs:
        lines = para.split("\n")
        for line in lines:
            if line.startswith("On ") or line.startswith("One thing") or line.startswith("Here"):
                slow_print(f"  {BOLD(line)}", delay=0.01)
            else:
                slow_print(f"  {line}", delay=0.01)
        print_blank()

    wait_for_enter("  Press Enter to close your session…")
    return node.get("next")


def render_end(node, state):
    print_blank()
    print_divider()
    slow_print(f"  {ITALIC(state.interpolate(node['text']))}", delay=0.02)
    print_divider()
    print_blank()
    return None


# ── Main walk ──────────────────────────────────────────────────────────────────
RENDERERS = {
    "start":      render_start,
    "question":   render_question,
    "reflection": render_reflection,
    "bridge":     render_bridge,
    "decision":   render_decision,
    "summary":    render_summary,
    "end":        render_end,
}

def walk(tree, state):
    current_id = "START"
    visited = set()

    while current_id:
        if current_id in visited and current_id not in ("A3_D_FINAL",):
            # Safety: avoid infinite loops
            print(f"[ERROR] Loop detected at node '{current_id}'. Exiting.")
            break
        visited.add(current_id)

        node = tree.get(current_id)
        if not node:
            print(f"[ERROR] Node '{current_id}' not found in tree.")
            break

        renderer = RENDERERS.get(node["type"])
        if not renderer:
            print(f"[WARN] Unknown node type '{node['type']}'. Skipping.")
            current_id = node.get("next")
            continue

        current_id = renderer(node, state)


def main():
    print_blank()
    if not os.path.exists(TREE_PATH):
        print(f"[ERROR] Tree file not found: {TREE_PATH}")
        sys.exit(1)

    tree = load_tree(TREE_PATH)
    state = SessionState()
    walk(tree, state)


if __name__ == "__main__":
    main()
