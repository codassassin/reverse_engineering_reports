#!/usr/bin/env bash
# Generate <app>/report.pdf from <app>/report.roff using groff + ps2pdf.
# Usage: tools/make_pdf.sh <app_dir_name>
set -euo pipefail
APP_DIR="${1:?Usage: make_pdf.sh <app_dir>}"
ROFF="${APP_DIR}/report.roff"
PDF="${APP_DIR}/report.pdf"
[ -f "$ROFF" ] || { echo "missing $ROFF" >&2; exit 1; }
groff -Tps "$ROFF" | ps2pdf - "$PDF"
echo "wrote $PDF"
