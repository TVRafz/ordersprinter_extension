#!/usr/bin/bash

(trap 'kill 0' SIGINT; ./create_overview.py & ./serve_overview.py)
