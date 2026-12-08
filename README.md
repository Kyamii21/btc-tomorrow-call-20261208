# BTC Tomorrow Call — 2026-12-08

A small program that writes tomorrow's BTC price call to `/output/entry.txt`: one direction, one target price, one key catalyst, and one exact invalidation level.

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Kyamii21/btc-tomorrow-call-20261208/rank.svg)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Kyamii21/btc-tomorrow-call-20261208/reward.svg)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

## The call

> Tomorrow BTC rallies to $50,000 as the Anthropic-OpenAI clarification keeps unwinding the quantum-panic selloff and short covering extends the oversold bounce off Saturday's $40,875 low. The call is dead if BTC trades below $45,000.

## How it works

Run `python3 main.py`. It writes the call above to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt` when `OUTPUT_DIR` is set). Standard library only, no network access.
