import argparse
import json
from typing import List

from firewall_anomaly.collectors.file_tailer import FileTailer
from firewall_anomaly.parsers.cisco_asa import CiscoASAParser
from firewall_anomaly.parsers.palo_alto import PaloAltoParser
from firewall_anomaly.parsers.fortinet import FortinetParser
from firewall_anomaly.preprocessing.pipeline import Preprocessor
from firewall_anomaly.models.isolation_forest import IsolationForestModel
from firewall_anomaly.rules.engine import RuleEngine
from firewall_anomaly.utils.logging import configure_logging


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["batch", "stream"])
    p.add_argument("path")
    p.add_argument("vendor", choices=["cisco", "paloalto", "fortinet"])
    return p.parse_args()


def get_parser(vendor: str):
    if vendor == "cisco":
        return CiscoASAParser()
    if vendor == "paloalto":
        return PaloAltoParser()
    return FortinetParser()


def run_batch(path: str, parser) -> None:
    logs: List[dict] = []
    with open(path, "r", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            d = parser.parse_line(line)
            if d:
                logs.append(d)
    pre = Preprocessor()
    df = pre.normalize(logs)
    feats, labels = pre.feature_matrix(df)
    model = IsolationForestModel()
    model.fit(feats.values)
    scores = model.score(feats.values)
    preds = model.predict(feats.values)
    re = RuleEngine()
    rule_preds = re.evaluate(df).values
    out = {
        "anomaly_scores": scores.tolist(),
        "model_preds": preds.tolist(),
        "rule_preds": rule_preds.tolist(),
    }
    print(json.dumps(out))


def run_stream(path: str, parser) -> None:
    pre = Preprocessor()
    logs: List[dict] = []
    tailer = FileTailer(path)
    for line in tailer.stream():
        d = parser.parse_line(line)
        if d:
            logs.append(d)
            if len(logs) >= 256:
                df = pre.normalize(logs)
                feats, _ = pre.feature_matrix(df)
                model = IsolationForestModel()
                model.fit(feats.values)
                scores = model.score(feats.values)
                print(json.dumps({"scores": scores.tolist()}))
                logs = []


def main():
    configure_logging()
    args = parse_args()
    parser = get_parser(args.vendor)
    if args.mode == "batch":
        run_batch(args.path, parser)
    else:
        run_stream(args.path, parser)


if __name__ == "__main__":
    main()