# Agent Instructions

Read these first:

1. `phase-state.md` for project state (this repo is **complete/closed out**, Project 1 of the home network lab)
2. `ROADMAP.md`
3. `LESSONS-LEARNED.md`
4. `CHANGELOG.md`
5. `docs/project-closeout.md`

## Scope

Project 1 foundation: HA DNS (Pi-hole + Keepalived VIP), recursive DNS (Unbound), monitoring/alerting (Grafana + Prometheus), Tailscale + RustDesk remote access, Proxmox-hosted core services. Stops intentionally at this foundation.

The repository is public (Forgejo primary, public GitHub mirror).

Forgejo is the primary Git host; GitHub is a push mirror. CI runs on Forgejo on push (`.forgejo/workflows/validate.yml`). The GitHub mirror also runs `.github/workflows/docs-check.yml` on push to main and `.github/workflows/gitleaks.yml` on every push.

Run the offline repository checks with `bash scripts/check.sh`.

## Directories

`audit/`, `configs/`, `diagrams/`, `docs/`, `screenshots/`, `screenshots-redacted/`, `scripts/`

## Rules

- This repo is complete/closed out. Do not resume active build-out here; follow-up managed routing, switching, VLAN, firewall, and SSID work belongs in [netlab](https://github.com/stayZ3RO/netlab).
- Do not commit unless explicitly instructed.
- Do not modify infrastructure from this repo. It's documentation/portfolio, not a live control surface.
- Public-safe repo: never introduce secrets, tokens, private keys, or non-public-safe IPs/hostnames.
