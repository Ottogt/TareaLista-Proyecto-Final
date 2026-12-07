#!/bin/bash
cd "$(dirname "$0")/../tarealista" || exit 1
npm install
npm run dev
