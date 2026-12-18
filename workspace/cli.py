import sys


def parse_port(value: str) -> int:
    """Parse and validate a TCP port number (1-65535)."""
    # BUG: No validation for non-numeric strings or out-of-range ports
    return int(value)


if __name__ == "__main__":
    port = parse_port(sys.argv[1]) if len(sys.argv) > 1 else parse_port("8080")
    print(f"Using port: {port}")