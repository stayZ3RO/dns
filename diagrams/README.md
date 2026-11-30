# Architecture Diagrams

Two diagrams record the completed Project 1 lab. Both are hand-written SVG
files: edit them as text. Addresses are RFC 5737 documentation examples and
devices are shown by role, as the
[public safety checklist](../docs/public-safety-checklist.md) requires.

Both show the lab at closeout (2026-05-03). They are historical records,
not the current network. The current network core is documented in the
[netlab repository](https://github.com/stayZ3RO/netlab).

## Project 1 foundation

![Project 1 foundation at closeout](home-network-infra-lab-foundation.svg)

Edge chain, the flat LAN behind the Deco router, the HA DNS pair, the
Proxmox host with its guests, remote access through the Tailscale subnet
router, and alert delivery.

## DNS resolution and VIP failover

![DNS resolution and VIP failover](dns-resolution-and-failover-flow.svg)

The query path through the VIP, Pi-hole and each node's own Unbound, in the
normal state and after the Phase 3 failover test.

## Per-phase diagrams

Each phase page keeps its own text diagram:

| Phase | Page |
|---|---|
| Phase 1 | [Network control](../docs/phase-1-network-control/README.md#architecture) |
| Phase 3 | [HA DNS](../docs/phase-3-ha-dns/diagrams.md) |
| Phase 4 | [Monitoring and alerting](../docs/phase-4-monitoring-alerting/README.md#monitoring-flow) |
| Phase 5 | [Tailscale remote access](../docs/phase-5-tailscale-remote-access/README.md#remote-access-flow) |
| Phase 5.5 | [Tailscale subnet router](../docs/phase-5.5-tailscale-subnet-router/README.md) |
| Phase 6 | [Proxmox foundation](../docs/phase-6-proxmox-omada-foundation/diagrams.md) |
| Phase 6.5 | [RustDesk and VM hardening](../docs/phase-6.5-rustdesk-remote-access/diagrams.md) |

## Scope Boundary

This repository covers the HA DNS and core infrastructure foundation.

Managed router cutover, production VLAN segmentation, inter-VLAN firewall policy, and SSID-to-VLAN mapping belong in the separate network segmentation project.
