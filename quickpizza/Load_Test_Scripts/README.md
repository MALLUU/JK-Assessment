# QuickPizza Load Testing with Locust

## Overview
This folder contains a minimal Locust script (`locustfile.py`) and the steps to run load tests against the QuickPizza app. The script exercises public, unauthenticated endpoints so it runs out-of-the-box.

## Prerequisites
- Python 3.8+
- Locust
- Docker (to run QuickPizza locally)

Install Locust:
```powershell
python -m pip install locust
```

## Start the QuickPizza app (local)
Run the app in Docker and expose it on port 3333:
```powershell
docker run --name quickpizza_app --rm -d -p 3333:3333 ghcr.io/grafana/quickpizza-local:latest
```

Verify readiness:
```powershell
curl -s -o NUL -w "%{http_code}\n" http://localhost:3333/ready
```
Expect `200`.

## The Locust script
File: `Load_Test_Scripts/locustfile.py`
- User: `QuickPizzaUser` (`HttpUser`)
- Weighted tasks:
  - `GET /`, `GET /api/quotes`, `GET /api/names`, `GET /api/adjectives`
  - `GET /ready`, `GET /healthz`, `GET /api/get`
  - `POST /api/post`
- No hardcoded host. Use `--host` at runtime.

## Run a quick 1-minute test (HTML + CSV reports)
From the repo root:
```powershell
locust -f .\Load_Test_Scripts\locustfile.py -u 100 -r 10 -t 1m --headless --host http://localhost:3333 ^
  --html .\Load_Test_Scripts\locust_report.html ^
  --csv .\Load_Test_Scripts\results
```
Outputs:
- HTML: `Load_Test_Scripts/locust_report.html`
- CSVs: `Load_Test_Scripts/results_*.csv`

## Run a 5-minute test (HTML + CSV reports)
```powershell
locust -f .\Load_Test_Scripts\locustfile.py -u 100 -r 10 -t 5m --headless --host http://localhost:3333 ^
  --html .\Load_Test_Scripts\locust_report.html ^
  --csv .\Load_Test_Scripts\results
```

## Open the HTML report (Windows)
```powershell
powershell -NoLogo -NoProfile -Command "Start-Process .\Load_Test_Scripts\locust_report.html"
```

## Troubleshooting
- Connection errors / timeouts: ensure the app is running and reachable at `http://localhost:3333`.
- Different host/port: override at runtime:
  ```powershell
  locust -f .\Load_Test_Scripts\locustfile.py --host http://<host>:<port>
  ```
- Spawn rate: adjust `-r` to control how fast users ramp up.

## Stopping the app container
```powershell
docker stop quickpizza_app
```

## Customizing the test
- Add or change tasks in `locustfile.py` to hit more endpoints (e.g., `/api/pizza`, `/api/tools`, `/api/doughs`).
- Use task weights to vary mix.
- Add auth flows if your scenarios require them.
