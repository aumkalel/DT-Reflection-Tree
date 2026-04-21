import json
import re

with open("../tree/reflection-tree.json") as f:
    nodes_list = json.load(f)
nodes = {n["id"]: n for n in nodes_list}

state = {
    "answers": {},
    "axis1": {"internal": 0, "external": 0},
    "axis2": {"contribution": 0, "entitlement": 0},
    "axis3": {"self": 0, "altro": 0}
}

current = "START"

def get_children(pid):
    return [n for n in nodes_list if n.get("parentId")==pid]

def apply_signal(sig):
    if not sig: return
    axis, val = sig.split(":")
    if axis in state and val in state[axis]:
        state[axis][val] += 1

def dominant(axis):
    return max(state[axis], key=state[axis].get)

def render(text):
    # replace {NODE.answer}
    def repl(m):
        key = m.group(1)
        if key.endswith(".answer"):
            nid = key.split(".")[0]
            return state["answers"].get(nid, "")
        if key in ["axis1","axis2","axis3"]:
            return dominant(key)
        return ""
    return re.sub(r"\{([^}]+)\}", repl, text)

while True:
    node = nodes[current]
    print("\n" + render(node.get("text","")))
    apply_signal(node.get("signal"))

    if node["type"] == "end":
        break

    if node["type"] == "question":
        opts = node["options"]
        for i,o in enumerate(opts):
            print(f"{i+1}. {o}")
        while True:
            try:
                c = int(input("Choose: ")) - 1
                if 0 <= c < len(opts):
                    break
            except:
                pass
            print("Invalid choice. Try again.")
        ans = opts[c]
        state["answers"][current] = ans
        children = get_children(current)
        current = children[0]["id"]

    elif node["type"] == "decision":
        rules = node["options"].split(";")
        # last answered node
        if not state["answers"]:
            raise RuntimeError("Decision reached before any answer.")
        last_q = list(state["answers"].keys())[-1]
        prev = state["answers"][last_q]
        moved = False
        for r in rules:
            cond, target = r.split(":")
            vals = cond.replace("answer=","").split("|")
            if prev in vals:
                current = target
                moved = True
                break
        if not moved:
            raise RuntimeError("No decision rule matched for answer: "+prev)

    elif node["type"] in ["reflection","bridge","start"]:
        children = get_children(current)
        if "target" in node and node.get("target"):
            current = node["target"]
        else:
            current = children[0]["id"]

    elif node["type"] == "summary":
        print("\n📊 Summary:")
        print(render(node["text"]))
        children = get_children(current)
        current = children[0]["id"]