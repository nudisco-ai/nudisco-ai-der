"""Offline checks for der's four reviewed n8n examples.

This validates a deliberately small publication contract, not arbitrary n8n
workflows. Unknown fields fail closed because they can enable credentials,
scripts, persistence, retries, or additional requests. Expressions are compared
with reviewed field selectors and are never evaluated. Native import/runtime
behavior remains a separate check.
"""

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "n8n-nodes-base."
VERSIONS = {
    "manualTrigger": 1,
    "rssFeedRead": 1.2,
    "limit": 1,
    "set": 3.4,
    "httpRequest": 4.2,
}
FILES = {
    "nudisco-ai-rss-reader.json": ("manualTrigger", "rssFeedRead", "limit", "set"),
    "nudisco-ai-public-api-record.json": ("manualTrigger", "httpRequest"),
    "nudisco-ai-public-api-search.json": ("manualTrigger", "httpRequest"),
    "nudisco-ai-response-headers.json": ("manualTrigger", "httpRequest"),
}
RSS_URL = "https://nudisco-ai.whoismister-e.workers.dev/rss.xml"
SEARCH_URL = "https://nudisco-api.whoismister-e.workers.dev/api/v1/search"
RECORD_URL = "https://nudisco-api.whoismister-e.workers.dev/api/v1/records/REPLACE-WITH-PUBLIC-ID"
HEAD_URL = "https://nudisco-ai.whoismister-e.workers.dev/"
SELECTORS = {
    "title": "={{ $json.title || '' }}",
    "link": "={{ $json.link || '' }}",
    "date": "={{ $json.pubDate || $json.isoDate || '' }}",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def keys(value, required, context, optional=()):
    require(isinstance(value, dict), f"{context}: expected an object")
    required, optional = set(required), set(optional)
    require(required <= value.keys(), f"{context}: missing fields {sorted(required - value.keys())}")
    require(value.keys() <= required | optional,
            f"{context}: unexpected fields {sorted(value.keys() - required - optional)}")


def literal_string(value, context):
    require(isinstance(value, str) and bool(value.strip()), f"{context}: expected nonempty text")
    require(not value.startswith("="), f"{context}: dynamic expressions are not allowed")
    require(not any(ord(c) < 32 for c in value), f"{context}: control characters are not allowed")
    return value


def read_json(path):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f"{path.name}: duplicate JSON key {key}")
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError(f"{path.name}: non-JSON numeric constant {value}")

    require(path.is_file() and not path.is_symlink(), f"{path.name}: expected a regular file")
    require(path.stat().st_size <= 65536, f"{path.name}: exceeds the reviewed template size budget")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs,
                      parse_constant=invalid_constant)


def pairs_map(value, context):
    keys(value, {"parameters"}, context)
    require(isinstance(value["parameters"], list), f"{context}: expected a parameter list")
    result = {}
    for pair in value["parameters"]:
        keys(pair, {"name", "value"}, context)
        name = literal_string(pair["name"], context)
        require(name not in result, f"{context}: duplicate parameter {name}")
        result[name] = literal_string(pair["value"], f"{context}.{name}")
    return result


def validate_settings(settings, context):
    expected = {
        "executionOrder": "v1",
        "executionTimeout": 30,
        "saveDataErrorExecution": "none",
        "saveDataSuccessExecution": "none",
        "saveManualExecutions": False,
        "saveExecutionProgress": False,
    }
    keys(settings, expected, f"{context}.settings")
    for field, value in expected.items():
        require(type(settings[field]) is type(value) and settings[field] == value,
                f"{context}.settings.{field}: expected {value!r}")


def validate_graph(nodes, connections, expected_types, context):
    """Return nodes in execution order after checking reachability and cycles."""
    require(isinstance(nodes, list) and len(nodes) == len(expected_types),
            f"{context}: unexpected node count")
    by_name, ids, kinds = {}, set(), {}
    for node in nodes:
        keys(node, {"parameters", "id", "name", "type", "typeVersion", "position", "retryOnFail"},
             f"{context}.node", {"notes", "notesInFlow"})
        name = literal_string(node["name"], f"{context}.node.name")
        node_id = literal_string(node["id"], f"{context}.{name}.id")
        require(name not in by_name and node_id not in ids, f"{context}: duplicate node name or id")
        require(node["type"] in {PREFIX + k for k in VERSIONS},
                f"{context}.{name}: unapproved node type")
        kind = node["type"][len(PREFIX):]
        version = node["typeVersion"]
        require(type(version) in (int, float) and version == VERSIONS[kind],
                f"{context}.{name}: unreviewed node version")
        require(node["retryOnFail"] is False, f"{context}.{name}: retries must be disabled")
        require(isinstance(node["parameters"], dict), f"{context}.{name}: parameters must be an object")
        if "notes" in node:
            require(isinstance(node["notes"], str), f"{context}.{name}: notes must be text")
        if "notesInFlow" in node:
            require(type(node["notesInFlow"]) is bool, f"{context}.{name}: notesInFlow must be boolean")
        position = node["position"]
        require(isinstance(position, list) and len(position) == 2
                and all(type(v) in (int, float) and math.isfinite(v) for v in position),
                f"{context}.{name}: invalid canvas position")
        by_name[name], kinds[name] = node, kind
        ids.add(node_id)

    triggers = [name for name in by_name if kinds[name] == "manualTrigger"]
    require(len(triggers) == 1, f"{context}: expected one manual trigger")
    require(isinstance(connections, dict), f"{context}: connections must be an object")
    adjacency = {name: [] for name in by_name}
    indegree = {name: 0 for name in by_name}
    for source, outputs in connections.items():
        require(source in by_name, f"{context}: connection source is not a node")
        keys(outputs, {"main"}, f"{context}.connections.{source}")
        main = outputs["main"]
        require(isinstance(main, list) and len(main) == 1 and isinstance(main[0], list),
                f"{context}: only the main output is allowed")
        for edge in main[0]:
            keys(edge, {"node", "type", "index"}, f"{context}.edge")
            require(isinstance(edge["node"], str) and edge["node"] in by_name,
                    f"{context}: connection target is not a node")
            require(edge["type"] == "main" and type(edge["index"]) is int and edge["index"] == 0,
                    f"{context}: unexpected connection channel")
            target = edge["node"]
            require(target not in adjacency[source], f"{context}: duplicate connection")
            adjacency[source].append(target)
            indegree[target] += 1

    # Kahn's algorithm checks the entire graph, including disconnected cycles.
    pending = [name for name, count in indegree.items() if count == 0]
    remaining = dict(indegree)
    order = []
    while pending:
        name = pending.pop()
        order.append(name)
        for target in adjacency[name]:
            remaining[target] -= 1
            if remaining[target] == 0:
                pending.append(target)
    require(len(order) == len(nodes), f"{context}: graph contains a cycle")
    seen, pending = set(), [triggers[0]]
    while pending:
        name = pending.pop()
        if name not in seen:
            seen.add(name)
            pending.extend(adjacency[name])
    require(len(seen) == len(nodes), f"{context}: graph is disconnected from the manual trigger")
    require(indegree[triggers[0]] == 0, f"{context}: manual trigger has an incoming edge")
    require(tuple(kinds[name] for name in order) == expected_types,
            f"{context}: node order bypasses the reviewed processing steps")
    require(all(len(adjacency[name]) == (0 if i == len(order) - 1 else 1)
                for i, name in enumerate(order)), f"{context}: branching is outside the reviewed graph")
    return [by_name[name] for name in order]


def validate_http(node, search, context):
    record = context == "nudisco-ai-public-api-record.json"
    public_json = search or record
    params = node["parameters"]
    fields = {"method", "url", "authentication", "sendQuery", "sendHeaders", "specifyHeaders",
              "headerParameters", "sendBody", "options"}
    if public_json:
        fields |= {"specifyQuery", "queryParameters"}
    keys(params, fields, f"{context}.http")
    require(params["method"] == ("GET" if public_json else "HEAD"),
            f"{context}: only the reviewed GET or HEAD method is allowed")
    require(params["url"] == (SEARCH_URL if search else RECORD_URL if record else HEAD_URL),
            f"{context}: request must use the fixed public URL")
    require(params["authentication"] == "none", f"{context}: authentication is not allowed")
    require(params["sendBody"] is False, f"{context}: request bodies are not allowed")
    require(params["sendQuery"] is public_json, f"{context}: unexpected query mode")
    if search:
        require(params["specifyQuery"] == "keypair", f"{context}: query must use literal key/value pairs")
        query = pairs_map(params["queryParameters"], f"{context}.query")
        keys(query, {"q", "edition", "limit"}, f"{context}.query")
        require(query["edition"] == "regular", f"{context}: preserve the regular edition")
        require(query["limit"].isascii() and query["limit"].isdigit()
                and 1 <= int(query["limit"]) <= 10, f"{context}: search limit must be between 1 and 10")
    if record:
        require(params["specifyQuery"] == "keypair", f"{context}: query must use literal key/value pairs")
        query = pairs_map(params["queryParameters"], f"{context}.query")
        require(query == {"edition": "regular"}, f"{context}: record template must retain its reviewed edition placeholder")
    require(params["sendHeaders"] is True and params["specifyHeaders"] == "keypair",
            f"{context}: explicit reviewed headers are required")
    headers = pairs_map(params["headerParameters"], f"{context}.headers")
    require(headers == {"Accept": "application/json" if public_json else "text/html", "Cache-Control": "no-store"},
            f"{context}: unexpected request headers")
    options = params["options"]
    keys(options, {"redirect", "timeout", "response"}, f"{context}.http.options")
    keys(options["redirect"], {"redirect"}, f"{context}.redirect")
    keys(options["redirect"]["redirect"], {"followRedirects"}, f"{context}.redirect.redirect")
    require(options["redirect"]["redirect"]["followRedirects"] is False,
            f"{context}: HTTP redirects must be disabled")
    require(type(options["timeout"]) is int and 0 < options["timeout"] <= 10000,
            f"{context}: HTTP timeout must be 1..10000 ms")
    keys(options["response"], {"response"}, f"{context}.response")
    response = options["response"]["response"]
    keys(response, {"responseFormat", "fullResponse", "neverError"}, f"{context}.response.response")
    require(response["responseFormat"] == ("json" if public_json else "text")
            and response["fullResponse"] is (not public_json)
            and response["neverError"] is (not public_json), f"{context}: unexpected response handling")


def validate_rss(nodes, context):
    rss, limit, fields = nodes[1:]
    params = rss["parameters"]
    keys(params, {"url", "options"}, f"{context}.rss")
    require(params["url"] == RSS_URL, f"{context}: RSS must use the fixed public URL")
    keys(params["options"], {"ignoreSSL"}, f"{context}.rss.options")
    require(params["options"]["ignoreSSL"] is False, f"{context}: RSS certificate verification must remain enabled")
    notes = rss.get("notes", "").lower()
    require("full feed" in notes and "no separate timeout or redirect" in notes,
            f"{context}: document the native RSS full-feed and timeout/redirect limitation")
    params = limit["parameters"]
    keys(params, {"maxItems", "keep"}, f"{context}.limit")
    require(type(params["maxItems"]) is int and params["maxItems"] == 10
            and params["keep"] == "firstItems", f"{context}: RSS output limit must keep the first 10 items")
    params = fields["parameters"]
    keys(params, {"mode", "assignments", "includeOtherFields", "options"}, f"{context}.fields")
    require(params["mode"] == "manual" and params["includeOtherFields"] is False
            and params["options"] == {}, f"{context}: extract only the reviewed fields")
    keys(params["assignments"], {"assignments"}, f"{context}.assignments")
    assignments = params["assignments"]["assignments"]
    require(isinstance(assignments, list) and len(assignments) == len(SELECTORS),
            f"{context}: expected title, link and date assignments")
    names, ids = set(), set()
    for assignment in assignments:
        keys(assignment, {"id", "name", "value", "type"}, f"{context}.assignment")
        name = literal_string(assignment["name"], f"{context}.assignment.name")
        assignment_id = literal_string(assignment["id"], f"{context}.assignment.id")
        require(name not in names and assignment_id not in ids, f"{context}: duplicate field assignment")
        require(name in SELECTORS and assignment["value"] == SELECTORS[name]
                and assignment["type"] == "string", f"{context}: unreviewed field selector expression")
        names.add(name)
        ids.add(assignment_id)


def validate_workflows(root=ROOT):
    root = Path(root)
    folder = root / "workflows" / "n8n"
    require(folder.is_dir() and not folder.is_symlink() and not folder.parent.is_symlink(),
            "workflows/n8n: expected a real directory")
    require({p.name for p in folder.iterdir()} == set(FILES),
            "workflows/n8n: unexpected workflow inventory")
    names = set()
    for filename, expected_types in FILES.items():
        workflow = read_json(folder / filename)
        keys(workflow, {"name", "nodes", "connections", "active", "settings"}, filename, {"pinData"})
        name = literal_string(workflow["name"], f"{filename}.name")
        require(name.startswith("nudisco ai") and name not in names,
                f"{filename}: expected a distinct nudisco ai workflow name")
        names.add(name)
        require(workflow["active"] is False, f"{filename}: workflow must be inactive")
        require(workflow.get("pinData", {}) == {}, f"{filename}: pinned execution data is not allowed")
        validate_settings(workflow["settings"], filename)
        ordered = validate_graph(workflow["nodes"], workflow["connections"], expected_types, filename)
        require(ordered[0]["parameters"] == {}, f"{filename}: manual trigger must have no parameters")
        if "rssFeedRead" in expected_types:
            validate_rss(ordered, filename)
        else:
            validate_http(ordered[1], filename == "nudisco-ai-public-api-search.json", filename)
    return {"n8n_workflows": len(FILES)}


if __name__ == "__main__":
    print(json.dumps(validate_workflows(), sort_keys=True))
