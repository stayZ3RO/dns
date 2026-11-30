# Phase 4 Monitoring Configs 📁

This folder contains sanitized configuration files used for Phase 4 monitoring and alerting.

## Included configs

- `docker-compose.yml`
- `prometheus.yml`
- `alert.rules.yml`
- `alertmanager.yml`
- `blackbox.yml`
- Grafana datasource provisioning in `grafana/provisioning/datasources/prometheus.yml`

Grafana dashboard exports and dashboard provisioning files are not included in this repository.

## Notes

- The Grafana admin password in `docker-compose.yml` has been sanitized and replaced with `CHANGE_ME`.
- Addresses are sanitized documentation examples.
- The baseline Alertmanager configuration is UI-only and sends no notifications.

## Monitored endpoints

- `dns-primary`, `192.0.2.60`
- `dns-secondary`, `192.0.2.61`
- HA DNS VIP, `192.0.2.20`

## Optional Discord delivery

`alertmanager.discord.yml` and `docker-compose.discord.yml` provide an
explicit opt-in receiver. The baseline stays UI-only. These are sanitized
examples, not a record of the live deployment.

Stage the baseline files in the directory layout expected by Compose:
`prometheus/prometheus.yml`, `prometheus/alert.rules.yml`,
`alertmanager/alertmanager.yml`, and `blackbox/blackbox.yml`. Copy the two
Discord files beside `docker-compose.yml`. Grafana dashboards remain a
separate owner input.

Create a private directory outside the checkout, with mode 0700. Place the
webhook URL in `discord_webhook_url` there with mode 0600; give the container
user read access. Never paste the URL into YAML or a shell command history.
Set `ALERTMANAGER_SECRET_DIR` to that directory's absolute path. The bind
mount is read-only and refuses to create a missing source file.

Before the owner starts the example stack, validate its merged configuration:

```sh
docker compose -f docker-compose.yml -f docker-compose.discord.yml config --quiet
docker compose -f docker-compose.yml -f docker-compose.discord.yml run --rm --no-deps \
  --entrypoint amtool alertmanager check-config /etc/alertmanager/alertmanager.yml
```

The override replaces the baseline config mount, routes to `discord`, and
mounts the matching webhook file. Both firing and resolved alerts are sent.
Omit the override to return to UI-only routing, then recreate Alertmanager
in the owner's deployment sitting.

`python3 scripts/test-discord-notifications.py` checks the wiring with
PyYAML, validates with `amtool`, and runs Alertmanager against a loopback fake
Discord server. It proves synthetic firing and resolved delivery without a
real webhook or external notification. `bash scripts/check.sh` includes it;
install `prometheus`, `python3-yaml`, and Alertmanager 0.28.1 (including
`amtool`) first. The opt-in override pins that Alertmanager version for
`webhook_url_file` support.
