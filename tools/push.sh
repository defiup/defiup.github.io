#!/bin/sh
# The only way to push the site: the check runs first and a failure stops the push.
set -e
cd "$(dirname "$0")/.."
python3 tools/check_site.py
git -c push.negotiate=true push origin main
