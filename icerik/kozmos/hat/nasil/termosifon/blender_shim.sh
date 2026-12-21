#!/bin/bash
# blender -b --factory-startup -P sahne.py -- args  ->  python3 (bpy) sahne.py -- args
while [ "$1" != "-P" ]; do shift; done; shift; S="$1"; shift
exec python3 "$S" "$@"
