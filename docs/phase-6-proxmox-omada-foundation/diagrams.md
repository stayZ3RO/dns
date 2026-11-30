# Phase 6 Diagrams: Proxmox, Omada & Monitoring Foundation

## Service Layout

```text
Proxmox Host - 192.0.2.80
├── Omada Controller LXC - 192.0.2.10
└── Docker Monitoring VM - 192.0.2.81
    ├── Grafana
    ├── Prometheus
    ├── Alertmanager
    └── Blackbox Exporter
```

---

## Final Infrastructure Foundation

![Project 1 foundation at closeout](../../diagrams/home-network-infra-lab-foundation.svg)

---

## What This Shows

- Proxmox hosts the infrastructure service layer.
- Omada Controller runs in an LXC container.
- Monitoring services run in a dedicated Docker VM.
- Grafana, Prometheus, Alertmanager, and exporters are isolated from the desktop workstation.
- Core infrastructure services now operate independently from daily-use systems.

---

## Result

Phase 6 migrates core infrastructure services into Proxmox, improving operational stability, service separation, and long-term maintainability.
