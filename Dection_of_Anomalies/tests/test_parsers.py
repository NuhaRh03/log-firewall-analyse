import unittest
from firewall_anomaly.parsers.cisco_asa import CiscoASAParser
from firewall_anomaly.parsers.palo_alto import PaloAltoParser
from firewall_anomaly.parsers.fortinet import FortinetParser


class TestParsers(unittest.TestCase):
    def test_cisco(self):
        parser = CiscoASAParser()
        line = "Jan 10 12:01:02 ASA-6-302013: Built outbound TCP connection from 10.0.0.1/12345 to 10.0.0.2/80 , allow protocol tcp"
        d = parser.parse_line(line)
        self.assertIsNotNone(d)
        self.assertEqual(d["src_ip"], "10.0.0.1")
        self.assertEqual(d["dst_port"], 80)

    def test_palo(self):
        parser = PaloAltoParser()
        line = "2024/01/01 10:00:00,TRAFFIC,10.0.0.1,10.0.0.2,12345,80,TCP,allow"
        d = parser.parse_line(line)
        self.assertIsNotNone(d)
        self.assertEqual(d["action"], "allow")

    def test_forti(self):
        parser = FortinetParser()
        line = "time=2024-01-01 10:00:00 srcip=10.0.0.1 srcport=12345 dstip=10.0.0.2 dstport=80 proto=TCP action=accept"
        d = parser.parse_line(line)
        self.assertIsNotNone(d)
        self.assertEqual(d["dst_ip"], "10.0.0.2")


if __name__ == "__main__":
    unittest.main()