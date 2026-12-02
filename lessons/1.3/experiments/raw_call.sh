#!/usr/bin/env bash
mkdir -p runs
curl -s https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "authorization: Bearer $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -d @"$1" \
  -D runs/headers.txt -o runs/reply.json -w "HTTP %{http_code}\n"
