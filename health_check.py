import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def main():
    parser = argparse.ArgumentParser(description="Check the health endpoint.")
    parser.add_argument("--url", default="http://127.0.0.1:5000/health")
    args = parser.parse_args()

    try:
        with urlopen(args.url, timeout=3) as response:
            status_code = response.status
            payload = json.load(response)

        if status_code == 200 and payload.get("status") == "ok":
            print(f"Healthy {args.url}")
            return 0

        print(f"Unhealthy response from {args.url}")
        return 1
    except HTTPError as error:
        print(f"HTTP {error.code} from {args.url}")
        return 1
    except (URLError, TimeoutError):
        print(f"Connection failed for {args.url}")
        return 1
    except (json.JSONDecodeError, UnicodeDecodeError, AttributeError):
        print(f"Invalid health response from {args.url}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
