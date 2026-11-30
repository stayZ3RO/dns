"""Validate opt-in wiring and firing/resolved delivery to a loopback fake Discord."""
import datetime
import http.server
import json
import pathlib
import queue
import shutil
import socket
import subprocess
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configs/phase-4-monitoring-alerting'


class DiscordNotifications(unittest.TestCase):
    def test_opt_in_firing_and_resolved(self):
        config = yaml.safe_load((CONFIG / 'alertmanager.discord.yml').read_text())
        baseline = yaml.safe_load((CONFIG / 'alertmanager.yml').read_text())
        self.assertEqual(baseline['route']['receiver'], 'local-ui')
        receiver = config['receivers'][0]
        self.assertEqual(config['route']['receiver'], receiver['name'])
        discord = receiver['discord_configs'][0]
        self.assertTrue(discord['send_resolved'])
        self.assertEqual(discord['webhook_url_file'], '/etc/alertmanager/secrets/discord_webhook_url')
        override = yaml.safe_load((CONFIG / 'docker-compose.discord.yml').read_text())
        volumes = override['services']['alertmanager']['volumes']
        mount = next(v for v in volumes if isinstance(v, dict) and v['target'] == discord['webhook_url_file'])
        self.assertTrue(mount['read_only'])
        self.assertFalse(mount['bind']['create_host_path'])
        self.assertIn('ALERTMANAGER_SECRET_DIR', mount['source'])
        self.assertTrue(any(isinstance(v, str) and v.endswith(':/etc/alertmanager/alertmanager.yml:ro')
                            and v.startswith('./alertmanager.discord.yml:') for v in volumes))

        received = queue.Queue()

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                received.put(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
                self.send_response(204)
                self.end_headers()

            def log_message(self, *args):
                pass

        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                root = pathlib.Path(tmp)
                secret = root / 'synthetic-webhook'
                secret.write_text(f'http://127.0.0.1:{server.server_port}/synthetic')
                discord['webhook_url_file'] = str(secret)
                config['route'].update(group_wait='0s', group_interval='1s', repeat_interval='1m')
                file = root / 'alertmanager.yml'
                file.write_text(yaml.safe_dump(config))
                subprocess.run(['amtool', 'check-config', str(file)], check=True)
                with socket.socket() as sock:
                    sock.bind(('127.0.0.1', 0))
                    port = sock.getsockname()[1]
                binary = shutil.which('alertmanager') or shutil.which('prometheus-alertmanager')
                self.assertIsNotNone(binary, 'install Alertmanager')
                with (root / 'process.log').open('w+') as log:
                    proc = subprocess.Popen([binary, '--config.file='+str(file),
                                             '--storage.path='+str(root / 'data'),
                                             '--web.listen-address=127.0.0.1:'+str(port),
                                             '--cluster.listen-address='], stdout=log, stderr=log)
                    try:
                        base = f'http://127.0.0.1:{port}'
                        for _ in range(100):
                            try:
                                urllib.request.urlopen(base+'/-/ready', timeout=1).close()
                                break
                            except (OSError, urllib.error.URLError):
                                time.sleep(0.1)
                        else:
                            log.seek(0)
                            self.fail(log.read())
                        now = datetime.datetime.now(datetime.timezone.utc)
                        alert = {'labels': {'alertname': 'SyntheticDNSFailure', 'severity': 'warning'},
                                 'startsAt': (now-datetime.timedelta(seconds=5)).isoformat(),
                                 'endsAt': (now+datetime.timedelta(minutes=5)).isoformat()}
                        for status in ['firing', 'resolved']:
                            if status == 'resolved':
                                alert['endsAt'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
                            request = urllib.request.Request(base+'/api/v2/alerts',
                                data=json.dumps([alert]).encode(), headers={'Content-Type': 'application/json'})
                            urllib.request.urlopen(request, timeout=3).close()
                            body = received.get(timeout=15)
                            self.assertIn(status, body['embeds'][0]['title'].lower())
                    finally:
                        proc.terminate()
                        proc.wait(timeout=5)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


if __name__ == '__main__':
    unittest.main()
