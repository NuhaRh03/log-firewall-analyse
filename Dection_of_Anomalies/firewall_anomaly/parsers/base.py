from typing import Dict, Optional


class BaseParser:
    device_type: str = "generic"

    def parse_line(self, line: str) -> Optional[Dict]:
        return None