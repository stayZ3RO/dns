# Roadmap

## Project 1 Status

**Complete / Closed Out**

This roadmap documents the completed scope of the HA DNS and core infrastructure foundation project.

Managed routing and switching moved to the follow-up [netlab project](https://github.com/stayZ3RO/netlab). Its original ER605/Omada cutover was replaced by a UniFi UDM Pro and USW-24-PoE on 2026-09-27. VLAN segmentation and firewall policy remain planned.

---

## Completed Phase Timeline

| Phase | Status | Focus |
|---|---|---|
| [Phase 1, Network Control](docs/phase-1-network-control/) | Complete | Baseline home network control and topology |
| [Phase 1.5, ISP Migration](docs/phase-1.5-isp-migration/) | Complete | Xfinity to AT&T Fiber migration |
| [Phase 2, DNS Control](docs/phase-2-dns-control/) | Complete | Centralized DNS with Pi-hole |
| [Phase 3, High Availability DNS](docs/phase-3-ha-dns/) | Complete | Keepalived, Gravity Sync (since replaced by Nebula Sync), and Unbound |
| [Phase 4, Monitoring & Alerting](docs/phase-4-monitoring-alerting/) | Complete | Prometheus, Grafana, Alertmanager, Discord alerts |
| [Phase 5, Tailscale Remote Access](docs/phase-5-tailscale-remote-access/) | Complete | Private remote administration |
| [Phase 5.5, Tailscale Subnet Router](docs/phase-5.5-tailscale-subnet-router/) | Complete | Remote LAN access through Tailscale subnet routing |
| [Phase 6, Proxmox, Omada & Docker Monitoring](docs/phase-6-proxmox-omada-foundation/) | Complete | Virtualization and service hosting foundation. The Omada controller is retired. |
| [Phase 6.5, RustDesk Remote Access & VM Hardening](docs/phase-6.5-rustdesk-remote-access/) | Complete | RustDesk, SSH hardening, Docker retention, Portainer Agent (no longer current), backups |

---

## Completed Capabilities

- network baseline documentation
- ISP migration and IP Passthrough documentation
- Pi-hole DNS control
- HA DNS VIP failover
- Gravity Sync replication (since replaced by Nebula Sync)
- Unbound recursive DNS
- Prometheus metrics collection
- Grafana dashboards
- Alertmanager routing
- Discord alert delivery
- Tailscale private remote access
- Proxmox-hosted services
- Docker monitoring migration
- RustDesk remote access
- Docker log rotation
- Prometheus retention limits
- Proxmox backups

---

## Moved to Separate Project

The following work was moved out of Project 1. The first three items were completed in [netlab](https://github.com/stayZ3RO/netlab); the UniFi refresh followed on 2026-09-27. Segmentation and policy items remain planned:

- ER605 production router cutover (historical, later replaced by UniFi)
- managed switch production cutover (historical, later replaced by UniFi)
- Deco AP mode migration (complete)
- VLAN segmentation
- inter-VLAN firewall rules
- trusted / lab / IoT / guest network isolation
- SSID-to-VLAN mapping (planned; wireless hardware support to be confirmed)

The [netlab project](https://github.com/stayZ3RO/netlab) documents the completed cutovers and the planned network segmentation and policy work.

---

## Closure Decision

This repository closes at the infrastructure foundation layer so it remains focused and reviewable.

The next project builds on top of this foundation instead of extending this repository into a broader networking, segmentation, and firewall-policy project.
