"""Regression tests for changes that could expand template behavior."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.validate_workflows import ROOT, validate_workflows


RSS = "nudisco-ai-rss-reader.json"
SEARCH = "nudisco-ai-public-api-search.json"
HEADERS = "nudisco-ai-response-headers.json"


class NudiscoAiWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="nudisco-ai-der-workflow-tests-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / "workflows", self.root / "workflows")

    def path(self, filename):
        return self.root / "workflows" / "n8n" / filename

    def mutate(self, filename, change):
        path = self.path(filename)
        data = json.loads(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(json.dumps(data), encoding="utf-8")

    def reject(self, filename, change, message):
        self.mutate(filename, change)
        with self.assertRaisesRegex(ValueError, message):
            validate_workflows(self.root)

    def test_reviewed_templates(self):
        self.assertEqual(validate_workflows(self.root), {"n8n_workflows": 4})

    def test_record_template_refuses_changed_destination(self):
        self.reject('nudisco-ai-public-api-record.json', lambda d: d['nodes'][1]['parameters'].update(url='https://example.invalid/record'), 'fixed public URL')

    def test_record_template_refuses_extra_parameter(self):
        self.reject('nudisco-ai-public-api-record.json', lambda d: d['nodes'][1]['parameters']['queryParameters']['parameters'].append({'name':'q','value':'fictional'}), 'reviewed edition placeholder')

    def test_active_workflow(self):
        self.reject(SEARCH, lambda d: d.update(active=True), "inactive")

    def test_post_request(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"].update(method="POST"), "GET or HEAD")

    def test_credentials(self):
        self.reject(SEARCH, lambda d: d["nodes"][1].update(credentials={"httpBasicAuth": {"id": "private"}}),
                    "unexpected fields.*credentials")

    def test_saved_executions(self):
        for key, value in (("saveDataErrorExecution", "all"), ("saveDataSuccessExecution", "all"),
                           ("saveManualExecutions", True), ("saveExecutionProgress", True)):
            with self.subTest(key=key):
                original = self.path(SEARCH).read_text(encoding="utf-8")
                self.reject(SEARCH, lambda d: d["settings"].update({key: value}), key)
                self.path(SEARCH).write_text(original, encoding="utf-8")

    def test_pin_data(self):
        self.reject(RSS, lambda d: d.update(pinData={"Run manually": [{"json": {"private": "record"}}]}),
                    "pinned execution data")

    def test_arbitrary_destination(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"].update(url="https://example.com/collect"),
                    "fixed public URL")

    def test_code_node(self):
        self.reject(RSS, lambda d: d["nodes"][3].update(type="n8n-nodes-base.code"), "unapproved node type")

    def test_cycle(self):
        def cycle(data):
            data["connections"][data["nodes"][-1]["name"]] = {
                "main": [[{"node": data["nodes"][0]["name"], "type": "main", "index": 0}]]
            }
        self.reject(RSS, cycle, "cycle")

    def test_disconnected_graph(self):
        self.reject(RSS, lambda d: d["connections"].pop(d["nodes"][0]["name"]), "disconnected")

    def test_limit_cannot_be_removed_or_expanded(self):
        for value in (0, 11, "10", True):
            with self.subTest(value=value):
                original = self.path(RSS).read_text(encoding="utf-8")
                self.reject(RSS, lambda d: d["nodes"][2]["parameters"].update(maxItems=value), "output limit")
                self.path(RSS).write_text(original, encoding="utf-8")

    def test_api_limit(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"]["queryParameters"]["parameters"][2].update(value="999"),
                    "search limit")

    def test_expression_is_not_executed(self):
        self.reject(RSS, lambda d: d["nodes"][3]["parameters"]["assignments"]["assignments"][0].update(
            value="={{ $env.SECRET }}"), "unreviewed field selector")

    def test_query_expression(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"]["queryParameters"]["parameters"][0].update(
            value="={{ $json.privateText }}"), "dynamic expressions")

    def test_redirects(self):
        self.reject(HEADERS, lambda d: d["nodes"][1]["parameters"]["options"]["redirect"]["redirect"].update(
            followRedirects=True), "redirects must be disabled")

    def test_request_timeout(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"]["options"].update(timeout=60000), "HTTP timeout")

    def test_pagination(self):
        self.reject(SEARCH, lambda d: d["nodes"][1]["parameters"]["options"].update(pagination={}),
                    "unexpected fields.*pagination")

    def test_retries(self):
        self.reject(SEARCH, lambda d: d["nodes"][1].update(retryOnFail=True), "retries must be disabled")

    def test_instance_metadata(self):
        self.reject(SEARCH, lambda d: d.update(meta={"instanceId": "private-instance"}), "unexpected fields.*meta")

    def test_limit_bypass(self):
        def bypass(data):
            feed, limit, fields = [node["name"] for node in data["nodes"][1:]]
            data["connections"][feed]["main"][0].append({"node": fields, "type": "main", "index": 0})
        self.reject(RSS, bypass, "branching")

    def test_duplicate_node_identity(self):
        self.reject(RSS, lambda d: d["nodes"][1].update(id=d["nodes"][0]["id"]), "duplicate node")

    def test_rss_transport_disclosure(self):
        self.reject(RSS, lambda d: d["nodes"][1].update(notes="Read ten items."), "native RSS")

    def test_duplicate_json_key(self):
        path = self.path(SEARCH)
        path.write_text(path.read_text(encoding="utf-8").replace("{", '{"active":true,', 1), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            validate_workflows(self.root)

    def test_unexpected_workflow(self):
        shutil.copyfile(self.path(SEARCH), self.path("extra.json"))
        with self.assertRaisesRegex(ValueError, "unexpected workflow inventory"):
            validate_workflows(self.root)


if __name__ == "__main__":
    unittest.main()
