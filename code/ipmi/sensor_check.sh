#!/usr/bin/env bash
set -euo pipefail
ipmitool sdr list || { echo "请确认已安装 ipmitool，并与 BMC 网络连通"; exit 1; }
