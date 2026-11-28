#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

for kind in empty sensitive address link; do
    git clone -q --local "$root" "$tmp/$kind"
    cd "$tmp/$kind"
    cp "$root/scripts/check.sh" scripts/check.sh
    bash scripts/check.sh > "$tmp/output"
    echo "PASS clean: $kind"
    case "$kind" in
        empty) touch fixture.md; expected='Empty Markdown files found:' ;;
        sensitive) touch fixture.pem; expected='Potential sensitive files found:' ;;
        address)
            python3 -c 'import ipaddress; print(ipaddress.IPv4Address(0x0a000007))' > fixture.txt
            git add fixture.txt
            git -c user.name=Fixture -c user.email=fixture@example.org -c commit.gpgSign=false commit -qm 'Seed address fixture'
            expected='FINDING fixture.txt:1:' ;;
        link)
            echo '[Fixture](missing-target.md)' > fixture.md
            git add fixture.md
            expected='Missing local link target: missing-target.md' ;;
    esac
    if bash scripts/check.sh > "$tmp/output" 2>&1; then
        echo "FAIL: $kind fixture passed" >&2
        exit 1
    fi
    grep -Fq "$expected" "$tmp/output" || { cat "$tmp/output" >&2; exit 1; }
    echo "PASS seeded failure caught: $kind"
done
