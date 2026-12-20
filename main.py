from pathlib import Path

UPGRADE = (
    "Off the heat, whisk a single raw egg yolk into the steaming broth until it thickens "
    "into a glossy, silky sauce that clings to every noodle like restaurant carbonara."
)


def render_upgrade() -> str:
    return f"{UPGRADE}\n"


def serve() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render_upgrade(), encoding="utf-8")


if __name__ == "__main__":
    serve()
