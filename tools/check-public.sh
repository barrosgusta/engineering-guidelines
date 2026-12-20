#!/bin/bash
# SPDX-License-Identifier: MIT
set -euo pipefail
for path in engineering-guidelines engineering-guidelines/tree/main/templates tideport airreps-eq/blob/main/docs/screenshots/airreps-eq-dark.png; do
    echo "Checking $path"
    curl -q --fail --silent --show-error --location --retry 3 --max-time 45 --output /dev/null "https://github.com/barrosgusta/$path"
done
