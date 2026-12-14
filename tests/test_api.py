import json
import unittest
from uuid import uuid4
from urllib.request import Request, urlopen
from urllib.error import HTTPError


BASE_URL = "http://127.0.0.1:8082"


def request(method, path, data=None):
    body = json.dumps(data).encode() if data is not None else None

    req = Request(
        BASE_URL + path,
        data=body,
        headers={"Content-Type": "application/json"},
        method=method
    )

    try:
        response = urlopen(req, timeout=10)
    except HTTPError as error:
        response = error

    with response:
        raw = response.read()
        return response.getcode(), json.loads(raw) if raw else None


class InventoryTests(unittest.TestCase):

    def machine_data(self):
        token = uuid4().hex[:12]

        return {
            "name": "test-" + token,
            "ip_address": f"2001:db8::{token[:4]}:{token[4:8]}:{token[8:]}",
            "os_name": "Debian 13",
            "status": "online"
        }

    def create_machine(self):
        data = self.machine_data()
        status, machine = request("POST", "/machines", data)
        self.assertEqual(status, 201)

        self.addCleanup(request, "DELETE", f"/machines/{machine['id']}")

        return data, machine

    def test_health(self):
        status, data = request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(data["status"], "ok")

    def test_crud(self):
        data, machine = self.create_machine()
        path = f"/machines/{machine['id']}"

        status, machines = request("GET", "/machines")
        self.assertEqual(status, 200)
        self.assertTrue(any(m["id"] == machine["id"] for m in machines))

        status, result = request("GET", path)
        self.assertEqual(status, 200)
        self.assertEqual(result["name"], data["name"])

        data["status"] = "maintenance"
        status, result = request("PUT", path, data)
        self.assertEqual(status, 200)
        self.assertEqual(result["status"], "maintenance")

        status, _ = request("DELETE", path)
        self.assertEqual(status, 204)

        status, _ = request("GET", path)
        self.assertEqual(status, 404)

    def test_duplicate(self):
        data, _ = self.create_machine()
        status, _ = request("POST", "/machines", data)
        self.assertEqual(status, 409)

    def test_invalid_ip(self):
        data = self.machine_data()
        data["ip_address"] = "invalid"
        status, _ = request("POST", "/machines", data)
        self.assertEqual(status, 422)

    def test_invalid_status(self):
        data = self.machine_data()
        data["status"] = "invalid"
        status, _ = request("POST", "/machines", data)
        self.assertEqual(status, 422)


if __name__ == "__main__":
    unittest.main()
