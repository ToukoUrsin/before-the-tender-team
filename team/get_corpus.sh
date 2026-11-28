#!/usr/bin/env bash
# Downloads the tender index (about 1.5 GB) from this repo's release "corpus-v1" into lab/corpus and lab/corpus_extra.
# Needs the GitHub CLI, signed in with an account that can see this repo: https://cli.github.com
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p lab/corpus lab/tmp
gh release download corpus-v1 -D lab/corpus -p '*.parquet' -p 'META.json' --clobber
gh release download corpus-v1 -D lab/tmp -p 'corpus_extra.tar.gz' --clobber
tar -xzf lab/tmp/corpus_extra.tar.gz -C lab
rm lab/tmp/corpus_extra.tar.gz
ls -lh lab/corpus
