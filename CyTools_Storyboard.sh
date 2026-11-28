#!/usr/bin/env sh
# Linux launcher: opens the ImGui window (add --cli for the command line). Not executed on Linux yet.
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ "$ROOT" = "/opt/cy.tool.storyboard" ]; then
    exec "$ROOT/runtime/python/bin/python" "$ROOT/app/cyinstaller_debian.py" "$@"
fi
exec "$ROOT/runtime/python/bin/python" "$ROOT/runtime/bootstrap.py" "$@"
