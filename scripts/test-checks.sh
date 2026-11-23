#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

run_checks() (
    echo "Markdown files found:"
    find . -name "*.md" | sort || true

    echo "Checking for files that should not be committed..."
    FOUND="$(find . \
      -path "./.git" -prune -o \
      \( \
        -name ".env" -o \
        -name ".env.local" -o \
        -name ".env.production" -o \
        -name ".env.*" -o \
        -name "*.pem" -o \
        -name "*.key" -o \
        -name "*.p12" -o \
        -name "*.pfx" -o \
        -name "id_rsa" -o \
        -name "id_ed25519" \
      \) -print)"
    if [ -n "$FOUND" ]; then
      echo "Potential sensitive files found:"
      echo "$FOUND"
      exit 1
    fi
    echo "No obvious sensitive files found."

    EMPTY_MD="$(find . -name "*.md" -type f -empty -print)"
    if [ -n "$EMPTY_MD" ]; then
      echo "Empty Markdown files found:"
      echo "$EMPTY_MD"
      exit 1
    fi
    echo "No empty Markdown files found."

    python3 scripts/check-public-safety.py || exit $?

    python3 scripts/check-relative-links.py
)

for kind in empty sensitive address link; do
    git clone -q --local "$root" "$tmp/$kind"
    cd "$tmp/$kind"
    run_checks > "$tmp/output"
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
    if run_checks > "$tmp/output" 2>&1; then
        echo "FAIL: $kind fixture passed" >&2
        exit 1
    fi
    grep -Fq "$expected" "$tmp/output" || { cat "$tmp/output" >&2; exit 1; }
    echo "PASS seeded failure caught: $kind"
done
