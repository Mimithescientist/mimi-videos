#!/bin/bash
# second pass picks up any shot whose frames were removed for a fix
cd "$(dirname "$0")"; while kill -0 $1 2>/dev/null; do sleep 5; done; ./render.sh a
