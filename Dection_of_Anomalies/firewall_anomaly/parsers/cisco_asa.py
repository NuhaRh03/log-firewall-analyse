import re
from typing import Dict, Optional

from .base import BaseParser


class CiscoASAParser(BaseParser):
    device_type = "cisco_asa"

    pattern = re.compile(
        r"^(?P<timestamp>\w{3} \d{1,2} \d{2}:\d{2}:\d{2}).*?ASA-.*?from (?P<src_ip>\d+\.\d+\.\d+\.\d+)(?:/(?P<src_port>\d+))? to (?P<dst_ip>\d+\.\d+\.\d+\.\d+)(?:/(?P<dst_port>\d+))? ,? (?P<action>\w+).*?protocol (?P<protocol>\w+)"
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