#!/bin/sh
# Start Ollama, pull the configured model, then keep serving (foreground wait).
#
# Avoid global `set -e`: `ollama pull` often fails transiently (network, manifest races)
# during first boot — we retry and surface logs instead of exiting silently.

MODEL="${OLLAMA_MODEL:-llama3.2:1b}"

fail() {
  echo "[ollama-bootstrap] ERROR: $*" >&2
  exit 1
}

echo "[ollama-bootstrap] MODEL=${MODEL}"

echo "[ollama-bootstrap] starting ollama serve..."
ollama serve >/tmp/ollama-serve.log 2>&1 &
serve_pid=$!

echo "[ollama-bootstrap] waiting for API (ollama list)..."
i=0
while [ "$i" -lt 180 ]; do
  if ollama list >/dev/null 2>&1; then
    break
  fi
  if ! kill -0 "$serve_pid" 2>/dev/null; then
    echo "--- tail ollama serve log ---" >&2
    tail -80 /tmp/ollama-serve.log >&2 || true
    fail "ollama serve exited before the API became ready (pid ${serve_pid} gone)."
  fi
  i=$((i + 1))
  sleep 1
done

if ! ollama list >/dev/null 2>&1; then
  tail -80 /tmp/ollama-serve.log >&2 || true
  fail "timeout waiting for ollama API after ${i}s."
fi

echo "[ollama-bootstrap] pulling ${MODEL} (first run can take a long time and ~GiB of disk)..."

pull_ok=0
attempt=1
max_attempts=8
while [ "$attempt" -le "$max_attempts" ]; do
  echo "[ollama-bootstrap] pull attempt ${attempt}/${max_attempts}"
  if ollama pull "${MODEL}"; then
    pull_ok=1
    break
  fi
  echo "[ollama-bootstrap] pull failed; sleeping 20s before retry..." >&2
  attempt=$((attempt + 1))
  sleep 20
done

if [ "$pull_ok" -ne 1 ]; then
  tail -80 /tmp/ollama-serve.log >&2 || true
  echo "--- ollama list ---" >&2
  ollama list >&2 || true
  fail "ollama pull '${MODEL}' failed after ${max_attempts} attempts (network/disk/model tag?)."
fi

echo "[ollama-bootstrap] verifying model with: ollama show ${MODEL}"
i=0
while [ "$i" -lt 60 ]; do
  if ollama show "${MODEL}" >/dev/null 2>&1; then
    echo "[ollama-bootstrap] ready — holding container open on ollama serve (pid ${serve_pid})."
    wait "$serve_pid"
    code=$?
    echo "[ollama-bootstrap] ollama serve exited ${code}" >&2
    exit "$code"
  fi
  i=$((i + 1))
  sleep 2
done

echo "--- ollama list ---" >&2
ollama list >&2 || true
fail "model '${MODEL}' did not register (try another tag or check 'docker compose logs ollama-primary')."
