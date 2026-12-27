# Courier Prime Slashed

Courier Prime with a slashed zero so `0` is distinguishable from `O`.
Four variants: Regular, Bold, Italic, Bold Italic.

Each variant's own `/` glyph is overlaid on its `0`, clipped to the zero's
outer outline (so nothing pokes out past the ring), and merged into a single
outline. Because the slash comes from the same variant, its weight and the
italic slant match automatically.

## Building

```bash
git clone --depth 1 https://github.com/quoteunquoteapps/CourierPrime /tmp/CourierPrime
fontforge -script build.py /tmp/CourierPrime/fonts/ttf
```

The generated TTFs are written to this directory and committed. Upstream
TTFs are not vendored: this repo is a submodule under
`~/dotfiles/.local/share/fonts/`, which fontconfig scans, so any `.ttf` here
gets installed. Run `fc-cache -f` after rebuilding.

## License

SIL Open Font License 1.1 (see `OFL.txt`), same as upstream Courier Prime.
