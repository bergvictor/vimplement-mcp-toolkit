#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

claude mcp add --transport http vimplement-data-tools \
  "https://mcp.apify.com/?actors=vimplement/document-to-markdown,vimplement/career-site-jobs,vimplement/sam-gov-federal-contracts-api,vimplement/sec-form-8k-material-events-api,vimplement/cisa-kev-nvd-cve-vulnerabilities-api" \
  --header "Authorization: Bearer ${APIFY_TOKEN}"
