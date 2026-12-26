#!/bin/bash
# local funnel smoke: /open, utm GET, /contact POST → assert log line shapes
cd "$(dirname "$0")" || exit 1
PORT=8971 node server.js > /tmp/tc_smoke.log 2>&1 &
SRV=$!
sleep 1.5
curl -s -o /dev/null -w "healthz=%{http_code}\n" http://127.0.0.1:8971/healthz
curl -s -o /dev/null -w "open=%{http_code} type=%{content_type}\n" "http://127.0.0.1:8971/open?t=trouve-collective-smoke"
curl -s -o /dev/null -w "utm=%{http_code}\n" "http://127.0.0.1:8971/?utm_source=test&utm_content=trouve-collective-t1"
curl -s -o /dev/null -w "contact=%{http_code}\n" -X POST -d "name=Smoke Test&email=smoke@example.com&message=Testing the relay&purpose=Hours or directions&t=smoke" http://127.0.0.1:8971/contact
sleep 1
kill $SRV 2>/dev/null
echo "=== log ==="
cat /tmp/tc_smoke.log
