from typing import List, Dict, Optional, Tuple
import pandas as pd
import numpy as np


class Preprocessor:
    def __init__(self):
        self.protocol_map = {}

    def normalize(self, logs: List[Dict]) -> pd.DataFrame:
        df = pd.DataFrame(logs)
        for col in ["src_port", "dst_port"]:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")
        df["protocol"] = df["protocol"].fillna("")
        df["action"] = df["action"].fillna("")
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df["src_ip"] = df["src_ip"].fillna("")
        df["dst_ip"] = df["dst_ip"].fillna("")
        return df

    def _ip_to_int(self, ip: str) -> Optional[int]:
        try:
            parts = [int(p) for p in ip.split(".")]
            if len(parts) != 4:
                return None
            return parts[0] << 24 | parts[1] << 16 | parts[2] << 8 | parts[3]
        except Exception:
            return None

    def feature_matrix(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        proto_vals = df["protocol"].unique().tolist()
        self.protocol_map = {p: i for i, p in enumerate(proto_vals)}
        df_feat = pd.DataFrame()
        df_feat["src_ip_int"] = df["src_ip"].map(lambda x: self._ip_to_int(x) or 0)
        df_feat["dst_ip_int"] = df["dst_ip"].map(lambda x: self._ip_to_int(x) or 0)
        df_feat["src_port"] = df["src_port"].fillna(0)
        df_feat["dst_port"] = df["dst_port"].fillna(0)
        df_feat["protocol_id"] = df["protocol"].map(lambda x: self.protocol_map.get(x, -1))
        df_feat["action_id"] = df["action"].map(lambda x: 1 if x == "allow" or x == "accept" else 0)
        ts = df["timestamp"].fillna(pd.Timestamp(0))
        df_feat["hour"] = ts.dt.hour
        df_feat["dow"] = ts.dt.dayofweek
        labels = pd.Series(np.zeros(len(df_feat), dtype=int))
        return df_feat, labels