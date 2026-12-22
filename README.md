# agy-catppuccin

Native [Catppuccin](https://github.com/catppuccin/catppuccin) color themes (`Latte`, `Frappe`, `Macchiato`, `Mocha`) for **Antigravity CLI (`agy` v1.6.1+)**, built with the official 26-color palette and **`Mauve`** default accent.

Unlike generic 16-color Base16/terminal imports (which map `accent` and `userFg` to ANSI Blue and dim comments to `Surface1`), these native JSON schemes define all 23 UI color roles, all 13 `code` syntax tokens, and bind `agy`'s built-in `catppuccin-*` Chroma syntax styles.

## Quick Import

Run directly inside an interactive `agy` session:

```text
/theme import https://github.com/trysingtime/agy-catppuccin/blob/main/themes/catppuccin-mocha.json
/theme import https://github.com/trysingtime/agy-catppuccin/blob/main/themes/catppuccin-macchiato.json
/theme import https://github.com/trysingtime/agy-catppuccin/blob/main/themes/catppuccin-frappe.json
/theme import https://github.com/trysingtime/agy-catppuccin/blob/main/themes/catppuccin-latte.json
```

## Auto Light / Dark (`adaptive`)

After importing `Catppuccin Latte` and `Catppuccin Mocha`, configure `~/.gemini/antigravity-cli/settings.json` to follow terminal appearance automatically:

```json
{
  "colorScheme": "adaptive",
  "lightColorScheme": "Catppuccin Latte",
  "darkColorScheme": "Catppuccin Mocha"
}
```

> **Tip**: `"paintScreen"` defaults to `false` so your terminal emulator's native background/opacity (e.g. Ghostty) is preserved. Set `"paintScreen": true` in `~/.gemini/antigravity-cli/themes/catppuccin-*.json` if your terminal uses a different theme and you want `agy` to paint the screen background via OSC 10/11/12.

## Development

```bash
python3 scripts/generate.py
python3 scripts/check.py
git config --local core.hooksPath .githooks
```

## License

MIT
