#!/usr/bin/env python3
"""
Daily Reflection Tree Agent
DeepThought Fellowship Assignment - Part B

Deterministic CLI agent that walks an employee through a daily reflection
using the reflection-tree.json file. No LLM calls at runtime.
"""

import json
import sys
import os
import textwrap
from pathlib import Path


def load_tree(path: str) -> dict:
    """Load and index the tree from a JSON file."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    nodes = {}
    children = {}  # parentId -> [child node ids in order]

    for node in data["nodes"]:
        nodes[node["id"]] = node
        pid = node.get("parentId")
        if pid:
            children.setdefault(pid, []).append(node["id"])

    return nodes, children


def interpolate(text: str, state: dict) -> str:
    """Replace {NodeId.answer} and {axis.dominant} placeholders."""
    for key, val in state.get("answers", {}).items():
        text = text.replace(f"{{{key}.answer}}", val)
    for axis in ["axis1", "axis2", "axis3"]:
        dominant = state.get("signals", {}).get(axis, {}).get("dominant", axis)
        text = text.replace(f"{{{axis}.dominant}}", dominant)
        summary_key = f"{axis}.summary"
        summary = state.get("summaries", {}).get(axis, "")
        text = text.replace(f"{{{axis}.summary}}", summary)
    return text


def print_wrapped(text: str, width: int = 70, indent: str = "") -> None:
    """Print text with word wrapping."""
    for para in text.split("\n"):
        if para.strip() == "":
            print()
        else:
            wrapped = textwrap.fill(para, width=width, initial_indent=indent,
                                    subsequent_indent=indent)
            print(wrapped)


def print_separator(char: str = "─", width: int = 70) -> None:
    print(char * width)


def get_user_choice(options: list) -> tuple:
    """Display options and get a valid choice from the user. Returns (index, answer_text)."""
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    print()
    while True:
        try:
            raw = input("  Your choice (enter number): ").strip()
            idx = int(raw)
            if 1 <= idx <= len(options):
                return idx - 1, options[idx - 1]
            else:
                print(f"  Please enter a number between 1 and {len(options)}.")
        except (ValueError, EOFError):
            print("  Please enter a valid number.")


def update_signals(state: dict, signal: str) -> None:
    """Update axis signal tallies."""
    if not signal:
        return
    axis, pole = signal.split(":")
    signals = state.setdefault("signals", {})
    axis_signals = signals.setdefault(axis, {"poles": {}})
    axis_signals["poles"][pole] = axis_signals["poles"].get(pole, 0) + 1
    # Recompute dominant
    poles = axis_signals["poles"]
    dominant = max(poles, key=poles.get)
    axis_signals["dominant"] = dominant


def resolve_dominant(state: dict, axis: str) -> str:
    return state.get("signals", {}).get(axis, {}).get("dominant", "unknown")


def route_decision(node: dict, state: dict) -> str | None:
    """Evaluate decision node rules and return the next node id."""
    route_on = node.get("routeOn")

    if route_on:
        # Route on axis dominant signal
        axis = route_on.split(".")[0]
        dominant = resolve_dominant(state, axis)
        for rule in node["options"]:
            if rule.startswith(f"signal="):
                # Format: "signal=axis:pole:TARGET_ID"
                rest = rule[len("signal="):]
                condition, target_id = rest.rsplit(":", 1)
                ax, pole = condition.split(":")
                if ax == axis and dominant == pole:
                    return target_id
        return None

    # Route on answer match
    # Format: "answer=opt1|opt2:TARGET_ID;answer=opt3:TARGET_ID2"
    answers = state.get("answers", {})

    for rule_group in node["options"]:
        rules = rule_group.split(";")
        for rule in rules:
            rule = rule.strip()
            if rule.startswith("answer="):
                rest = rule[len("answer="):]
                condition, target_id = rest.rsplit(":", 1)
                matching_answers = condition.split("|")
                # Find the most recent question answer to match against
                last_answer = state.get("last_answer", "")
                if last_answer in matching_answers:
                    return target_id

    return None


def find_children_of_type(parent_id: str, node_type: str, nodes: dict, children: dict) -> list:
    """Find child nodes of a given type under a parent."""
    result = []
    for child_id in children.get(parent_id, []):
        child = nodes[child_id]
        if child["type"] == node_type:
            result.append(child)
    return result


def build_summary(state: dict, nodes: dict) -> dict:
    """Build summary text for each axis based on dominant signals."""
    summaries = {}
    summary_node = nodes.get("SUMMARY")
    if not summary_node:
        return summaries

    templates = summary_node.get("summaryTemplates", {})
    for axis in ["axis1", "axis2", "axis3"]:
        dominant = resolve_dominant(state, axis)
        axis_templates = templates.get(axis, {})
        summaries[axis] = axis_templates.get(dominant, "")
    return summaries


def run_agent(tree_path: str) -> None:
    """Main agent loop."""
    nodes, children = load_tree(tree_path)

    state = {
        "answers": {},       # node_id -> answer text
        "signals": {},       # axis -> {poles: {pole: count}, dominant: pole}
        "summaries": {},     # axis -> summary string
        "last_answer": "",   # most recent answer (for decision routing)
        "path": []           # trace of visited node ids
    }

    os.system("cls" if os.name == "nt" else "clear")

    print()
    print_separator("═")
    print("  DAILY REFLECTION TREE".center(70))
    print("  DeepThought Fellowship — End-of-Day Check-in".center(70))
    print_separator("═")
    print()

    current_id = "START"

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(f"[ERROR] Node '{current_id}' not found. Stopping.")
            break

        state["path"].append(current_id)
        node_type = node["type"]
        text = interpolate(node.get("text") or "", state)

        # ── START ──────────────────────────────────────────────
        if node_type == "start":
            print_wrapped(text)
            print()
            input("  (Press Enter to begin) ")
            print()
            current_id = node.get("target") or _first_child(node, children)

        # ── QUESTION ───────────────────────────────────────────
        elif node_type == "question":
            print_separator()
            print()
            print_wrapped(text, indent="  ")
            print()
            _, answer = get_user_choice(node["options"])
            state["answers"][current_id] = answer
            state["last_answer"] = answer
            print()

            # Update signal if present
            if node.get("signal"):
                update_signals(state, node["signal"])

            # Next: first decision child, or first child
            next_id = _decision_child(node["id"], children, nodes)
            if not next_id:
                next_id = _first_child(node, children)
            current_id = next_id

        # ── DECISION ───────────────────────────────────────────
        elif node_type == "decision":
            next_id = route_decision(node, state)
            if not next_id:
                # fallback: first child
                next_id = _first_child(node, children)
            current_id = next_id

        # ── REFLECTION ─────────────────────────────────────────
        elif node_type == "reflection":
            print()
            print_separator("·")
            print_wrapped("  ✦ " + text, indent="    ")
            print_separator("·")
            print()
            input("  (Press Enter to continue) ")
            print()
            current_id = node.get("target") or _first_child(node, children)

        # ── BRIDGE ─────────────────────────────────────────────
        elif node_type == "bridge":
            print()
            print_wrapped("  — " + text, indent="    ")
            print()
            import time
            time.sleep(1.2)
            current_id = node.get("target") or _first_child(node, children)

        # ── SUMMARY ────────────────────────────────────────────
        elif node_type == "summary":
            state["summaries"] = build_summary(state, nodes)
            text = interpolate(node.get("text") or "", state)
            print()
            print_separator("═")
            print("  TODAY'S REFLECTION SUMMARY".center(70))
            print_separator("═")
            print()
            print_wrapped(text, indent="  ")
            print()
            input("  (Press Enter to close) ")
            print()
            current_id = node.get("target") or _first_child(node, children)

        # ── END ────────────────────────────────────────────────
        elif node_type == "end":
            print_separator("═")
            print_wrapped("  " + text)
            print_separator("═")
            print()
            current_id = None

        else:
            print(f"[WARN] Unknown node type: {node_type}. Skipping.")
            current_id = _first_child(node, children)

    # Print path trace (debug/audit)
    if "--trace" in sys.argv:
        print("\n[TRACE] Path taken:", " → ".join(state["path"]))


def _first_child(node: dict, children: dict) -> str | None:
    """Return the ID of the first child of a node, or None."""
    kids = children.get(node["id"], [])
    return kids[0] if kids else None


def _decision_child(parent_id: str, children: dict, nodes: dict) -> str | None:
    """Return the ID of the first decision-type child, or None."""
    for child_id in children.get(parent_id, []):
        if nodes[child_id]["type"] == "decision":
            return child_id
    return None


if __name__ == "__main__":
    # Allow custom path via argument, else default relative to script
    script_dir = Path(__file__).parent.parent
    default_tree = script_dir / "tree" / "reflection-tree.json"

    tree_path = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else str(default_tree)

    if not Path(tree_path).exists():
        print(f"Error: Tree file not found at {tree_path}")
        sys.exit(1)

    run_agent(tree_path)
