# Phase 3 Diagrams: High Availability DNS

## DNS Resolution and Failover Flow

![DNS resolution and VIP failover](../../diagrams/dns-resolution-and-failover-flow.svg)

---

## What This Shows

- Clients use a shared DNS virtual IP.
- Keepalived moves the VIP between Pi-hole nodes during failover.
- Each Pi-hole node uses its own local Unbound recursive resolver.
- Gravity Sync kept Pi-hole configuration aligned between nodes. Nebula Sync replaced it later.
- DNS remains available if the primary node is unavailable.

---

## Result

Phase 3 establishes resilient local DNS with automatic failover, recursive DNS resolution, and synchronized Pi-hole configuration between both nodes.
