#!/bin/sh
# Monta a pasta public/ que a Vercel publica: o site + os relatórios das suítes.
set -e

rm -rf public
mkdir -p public/reports/api public/reports/e2e public/reports/load

cp site/index.html site/styles.css site/main.js public/
cp tests-api/evidence/index.html public/reports/api/
cp -r tests-e2e/evidence/. public/reports/e2e/
cp tests-load/evidence/summary-load.html public/reports/load/
