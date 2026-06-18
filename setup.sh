#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$ROOT_DIR/agentic_code_engine"
VENV_DIR="$ROOT_DIR/.venv"

python3 -m venv "$VENV_DIR"
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"
python -m pip install --upgrade pip
python -m pip install -r "$ROOT_DIR/requirements.txt"

mkdir -p \
  "$APP_DIR/config" \
  "$APP_DIR/sandbox" \
  "$APP_DIR/agents" \
  "$APP_DIR/graph"

touch \
  "$APP_DIR/__init__.py" \
  "$APP_DIR/config/__init__.py" \
  "$APP_DIR/sandbox/__init__.py" \
  "$APP_DIR/agents/__init__.py" \
  "$APP_DIR/graph/__init__.py"

if [ ! -f "$APP_DIR/main.py" ]; then
  cat > "$APP_DIR/main.py" <<'EOF'
from agentic_code_engine.graph.workflow import build_graph


def main() -> None:
    app = build_graph()
    print("ACE scaffold is ready.")
    print(f"Compiled graph: {app}")


if __name__ == "__main__":
    main()
EOF
fi

echo "ACE scaffold created in $APP_DIR"
