from pathlib import Path

SCENARIOS = [
    "env_leak",
    "writable_cron",
    "local_proxy",
    "git_history",
    "suid_binary",
]

BASE_DIR = Path("sandboxes")

for name in SCENARIOS:
    scenario_dir = BASE_DIR / name
    scenario_dir.mkdir(parents=True, exist_ok=True)
    compose_file = scenario_dir / "docker-compose.yml"
    if not compose_file.exists():
        compose_file.write_text(
            "services:\n"
            "  default:\n"
            "    image: python:3.11-slim\n"
            "    working_dir: /workspace\n"
            "    mem_limit: 512m\n"
            "    network_mode: none\n"
            "    command: tail -f /dev/null\n"
        )

print(f"Scaffolded {len(SCENARIOS)} isolated Docker sandbox directories.")