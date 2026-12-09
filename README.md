# Friday 5 PM Hotfix: The Sharpest One Line

[![make.fun badge](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/pumagin/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/pumagin/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A small Python program that writes exactly one line — the git commit
message for a Friday 5 PM production hotfix — to `entry.txt`.

## The line

```
hotfix: revert Friday 5pm deploy; checkout double-charged cards
```

Friday, 5 PM, the deploy that was supposed to end the week just started
charging every customer twice. The fix is one word: revert. No ticket
noise, no explaining, no exclamation mark — a tired engineer glancing at
the log knows what broke and that it is fixed.

## Run

```sh
python3 main.py
```

This writes the line to `out/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR`
when set: absolute paths are used as-is, relative paths resolve from
the repository root).

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
