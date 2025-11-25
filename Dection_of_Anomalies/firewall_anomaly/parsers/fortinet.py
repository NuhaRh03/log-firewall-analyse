import re
from typing import Dict, Optional

from .base import BaseParser


class FortinetParser(BaseParser):
    device_type = "fortinet"

    pattern = re.compile(
        r"time=(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}).*? srcip=(?P<src_ip>\d+\.\d+\.\d+\.\d+) srcport=(?P<src_port>\d+) dstip=(?P<dst_ip>\d+\.\d+\.\d+\.\d+) dstport=(?P<dst_port>\d+) proto=(?P<protocol>\w+) action=(?P<action>accept|deny)"
    )

    def parse_line(self, line: str) -> Optional[Dict]:
        m = self.pattern.search(line)
        if not m:
            return None
        d = m.groupdict()
        return {
            "timestamp": d.get("timestamp"),
            "src_ip": d.get("src_ip"),
            "src_port": int(d["src_port"]) if d.get("src_port") else None,
            "dst_ip": d.get("dst_ip"),
            "dst_port": int(d["dst_port"]) if d.get("dst_port") else None,
            "protocol": (d.get("protocol") or "").lower(),
            "action": (d.get("action") or "").lower(),
            "device_type": self.device_type,
            "raw_line": line,
        }