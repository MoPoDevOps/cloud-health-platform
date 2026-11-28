# Cloud Health Platform

A lightweight Python Flask service that exposes a `/health` JSON endpoint for checking service status and readiness.

## Running the service locally

From the repository root, start the Flask server using the local virtual environment:

```powershell
.\.venv\Scripts\python.exe -m flask --app app run --host 127.0.0.1 --port 5000
```

Keep that terminal window open while the server is running. To test the endpoint, open a second terminal window and send a request:

```powershell
curl.exe -i "http://127.0.0.1:5000/health"
```

Press `Ctrl+C` in the first terminal window when you want to stop the server.

## Health endpoint response

A `GET` request to `http://127.0.0.1:5000/health` returns `HTTP 200 OK` and a JSON object containing `status`, `message`, and `version`.

By default, those values are `ok`, `Hello from Mo`, and `1.0`. You can set the `LAB_MESSAGE` environment variable before starting the server to customize the greeting message.

## Automated tests

Run the `pytest` suite from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The three tests use Flask's internal test client to verify the `200 OK` health response, `404 Not Found` handling for unknown routes, and `LAB_MESSAGE` environment variable overrides without needing a live listening port.

## External health check

With the service running, run `health_check.py` from the repository root to verify the live HTTP endpoint over the network:

```powershell
.\.venv\Scripts\python.exe health_check.py --url "http://127.0.0.1:5000/health"
$LASTEXITCODE
```

The script applies a 3-second timeout, verifies `HTTP 200` and `status == "ok"`, prints a short diagnostic (`Healthy`, `HTTP <code>`, `Connection failed`, or `Invalid/Unhealthy response`), and exits with code `0` (healthy) or `1` (unhealthy) for CI/CD pipeline checks.

## Running with Docker

Build the container image (served by `Waitress` as non-root user `appuser`, UID `10001`):

```powershell
docker build --tag cloud-health:1 .
```

Start the container mapping host port `8080` to container port `5000`:

```powershell
docker run --detach --name cloud-health --publish 127.0.0.1:8080:5000 cloud-health:1
```

Verify the live container endpoint and runtime user:

```powershell
.\.venv\Scripts\python.exe health_check.py --url "http://127.0.0.1:8080/health"
$LASTEXITCODE
docker exec cloud-health id
```

To pass a custom greeting, recreate the container with `--env "LAB_MESSAGE=Hello from Docker"`. Stop and remove the container when finished:

```powershell
docker stop cloud-health
docker rm cloud-health
```

## Troubleshooting the health check

`HTTP 404` means an HTTP server answered but the requested path was not found. Use `/health`.

`Connection failed` means the checker could not reach the target. Confirm the server or container is running and the URL uses its published host port.
