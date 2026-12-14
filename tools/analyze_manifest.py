#!/usr/bin/env python3
"""Extract package, permissions, services, receivers, activities from an APK manifest.

Requires: pip install pyaxmlparser
Usage: python3 analyze_manifest.py path/to/base.apk
"""
import sys
from pyaxmlparser import APK


def analyze_apk(path):
    apk = APK(path)
    print(f"Package: {apk.package}")
    print(f"Version: {apk.version_name}")

    print("\n--- PERMISSIONS ---")
    for p in sorted(apk.get_permissions()):
        print(f"  {p}")

    print("\n--- SERVICES (background execution) ---")
    for s in apk.get_services():
        print(f"  {s}")

    print("\n--- RECEIVERS (system-event wakeups) ---")
    for r in apk.get_receivers():
        print(f"  {r}")

    print("\n--- ACTIVITIES (foreground UI) ---")
    for a in apk.get_activities():
        print(f"  {a}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <base.apk>")
    analyze_apk(sys.argv[1])
