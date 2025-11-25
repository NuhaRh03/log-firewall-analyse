from typing import Dict, List
import pandas as pd


class RuleEngine:
    def __init__(self, port_scan_threshold: int = 20, deny_threshold: int = 50):
        self.port_scan_threshold = port_scan_threshold
        self.deny_threshold = deny_threshold

    def evaluate(self, df: pd.DataFrame) -> pd.Series:
        s = pd.Series([0] * len(df))
        if {"src_ip", "dst_port"}.issubset(df.columns):
            counts = df.groupby(["src_ip", "dst_port"]).size().reset_index(name="cnt")
            scanners = counts.groupby("src_ip")["cnt"].count()
            scan_ips = set(scanners[scanners >= self.port_scan_threshold].index)
            s = s.where(~df["src_ip"].isin(scan_ips), 1)
        if "action" in df.columns:
            deny_mask = df["action"].isin(["deny", "drop"])
            s = s.where(~deny_mask, 1)
        return s