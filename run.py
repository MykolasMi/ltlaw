"""Launcher: python -I run.py <module> [args]   (e.g. python -I run.py corpus meta.csv - data)

-I keeps Python from importing anything out of the current directory or the user's
site-packages; this file adds only the project root, so the ltlaw package is found.
"""
import os
import runpy
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
mod = sys.argv.pop(1)
runpy.run_module("ltlaw." + mod, run_name="__main__")
