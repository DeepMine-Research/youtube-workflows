"""Print the sample input offline, or run it with --live and an Apify token."""
import argparse
import json
import os
from pathlib import Path
from time import monotonic, sleep
from urllib.parse import quote
from urllib.request import Request, urlopen

BASE = "https://api.apify.com/v2"
SAMPLE = Path(__file__).with_name("youtube-search.json")


def collect(token, actor_input):
    def call(path, body=None):
        request = Request(BASE + path, data=None if body is None else json.dumps(body).encode(),
                          headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
        with urlopen(request, timeout=20) as result:
            return json.load(result)

    run = call("/acts/deepmine~youtube-scraper/runs?timeout=180&maxTotalChargeUsd=0.10", actor_input)["data"]
    run_path = "/actor-runs/" + quote(run["id"], safe="")
    deadline = monotonic() + 220
    while run["status"] in ("READY", "RUNNING", "ABORTING", "TIMING-OUT"):
        if monotonic() >= deadline:
            raise RuntimeError(f"Stopped waiting for {run['id']}; check its status in Apify Console.")
        sleep(4)
        run = call(run_path)["data"]
    if run["status"] != "SUCCEEDED" or not run.get("defaultDatasetId"):
        raise RuntimeError(f"Run {run['id']} ended with {run['status']}.")
    dataset = quote(run["defaultDatasetId"], safe="")
    return call(f"/datasets/{dataset}/items?clean=true&limit=50")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Start a billable Apify run")
    args = parser.parse_args()
    actor_input = json.loads(SAMPLE.read_text(encoding="utf-8"))
    if args.live and not os.environ.get("APIFY_TOKEN"):
        parser.error("Set APIFY_TOKEN before starting a live run.")
    print(json.dumps(collect(os.environ["APIFY_TOKEN"], actor_input) if args.live else actor_input, indent=2))


if __name__ == "__main__":
    main()
