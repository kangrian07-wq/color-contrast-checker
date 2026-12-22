# color-contrast-checker

Check WCAG 2.x contrast for a foreground/background hex pair — ratio,
AA/AAA verdicts for normal and large text, and, when a pair fails, the
nearest foreground shade that passes AA. Exit code is non-zero on AA
failure, so it works as a design-token CI check. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/color-contrast-checker
cd color-contrast-checker
python3 color_contrast_checker.py "#333333" "#ffffff"
# #333333 on #ffffff: 12.63:1
#   AA normal: PASS ...
python3 color_contrast_checker.py "#999999" "#ffffff"
# #999999 on #ffffff: 2.85:1
#   AA normal: FAIL ...
#   nearest AA-passing foreground: #767676 (4.54:1)
```

More pairs to try are in `examples/pairs.txt`.

## Tests

```bash
python3 -m unittest -v
```
