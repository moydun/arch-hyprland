# arch-hyprland

A spectral ghost-terminal Hyprland rice inspired by Gengar: deep violet surfaces,
cyan/cyan status accents, diamond workspaces, glitch-like contrast and a real
audio visualizer. The character is inspiration rather than a literal theme.

## What's inside

- Media widget combining MPRIS metadata with CAVA audio bars
- Per-workspace app icons and a drop-down Kitty terminal (`SUPER + grave`)
- Waybar with Nerd Font status and media controls
- Wofi launcher and wlogout power menu
- Kitty, Dunst, Waypaper and Awww
- Hyprlock and Hypridle
- Yazi terminal file manager

## Media controls

The center Waybar modules show MPRIS track metadata and a separate CAVA audio
visualizer.

- Left click: play/pause
- Right click: next track
- Scroll: previous/next track

Click a workspace app icon to focus that window. `SUPER + grave` toggles the
drop-down Kitty terminal.

Install the media stack with:

```bash
./install.sh --packages --theme
```

## File manager

`SUPER + Y` opens Yazi inside Kitty.

## Palette

| Role | Hex |
| --- | --- |
| background | `#0b0612` |
| background alt | `#170d24` |
| foreground | `#e0d0ff` |
| primary purple | `#a855f7` |
| bright purple | `#c084fc` |
| dim purple | `#6b3fa0` |
| phosphor green (accents only) | `#7cffb2` |
| warning pink | `#ff5c8a` |

Rounded 12–16px corners, soft shadows, blurred glass surfaces, 6/14 gaps and a
floating Waybar split into three islands. The old CRT scanline shader is kept in
the repo but disabled.

## What's inside

| Tracked path | Installs to | What it is |
| --- | --- | --- |
| `dotfiles/.bashrc` | `~/.bashrc` | purple prompt, useful aliases, fastfetch, `~/.bashrc.local` hook |
| `dotfiles/.config/hypr/` | `~/.config/hypr/` | `hyprland.lua`, `hyprlock.conf`, `hypridle.conf`, `shaders/crt.frag` |
| `dotfiles/.config/waybar/` | `~/.config/waybar/` | status islands with Nerd Font icons |
| `dotfiles/.config/wofi/` | `~/.config/wofi/` | polished glass launcher style |
| `dotfiles/.config/wlogout/` | `~/.config/wlogout/` | lock, logout, suspend, hibernate, shutdown and reboot menu |
| `dotfiles/.config/kitty/` | `~/.config/kitty/` | Kitty glass terminal theme |
| `dotfiles/.config/fastfetch/` | `~/.config/fastfetch/` | system information layout |
| `dotfiles/.config/waypaper/` | `~/.config/waypaper/` | wallpaper browser, theme and keybindings |
| `dotfiles/.config/dunst/` | `~/.config/dunst/` | themed notifications |
| `wallpapers/desktop-background.jpg` | `~/Pictures/wallpapers/` | original 2560×1440 abstract wallpaper |
| `scripts/apply-theme.sh` | — | applies GTK / icon / cursor / Qt theme |
| `packages/` | — | `official.txt` (pacman) + `aur.txt` (yay/paru) |
| `install.sh` | — | safe installer |

## Requirements

- Arch Linux, Wayland session.
- **Hyprland ≥ 0.56** — this rice uses the Lua config API (`hl.*`), not
  `hyprland.conf`.
- `JetBrainsMono Nerd Font` for the UI, `Terminess Nerd Font Mono` for the
  optional retro terminal look.
- An AUR helper (`yay` or `paru`) for `waypaper`, `wlogout` and the themes.
- PipeWire + WirePlumber (volume keys use `wpctl`).

## Install

```bash
git clone <your-repository-url> ~/arch-rice
cd ~/arch-rice
./install.sh --packages --theme
```

### Installer options

| Flag | Meaning |
| --- | --- |
| `-l`, `--link` | symlink configs into `$HOME` (default) |
| `-c`, `--copy` | copy configs instead of symlinking |
| `-p`, `--packages` | install official and AUR package lists |
| `--theme` | apply GTK/icons/cursor/Qt theme |
| `-n`, `--dry-run` | show what would happen, change nothing |
| `-t DIR`, `--target DIR` | install into `DIR` instead of `$HOME` |
| `-h`, `--help` | usage |

Existing files are moved to `~/.dotfiles-backup-<timestamp>/`, never deleted.
Re-running the installer replaces its own symlinks safely.

## Keybindings

`SUPER` is the main modifier.

| Binding | Action |
| --- | --- |
| `SUPER + Q` | Kitty |
| `SUPER + C` | close window |
| `SUPER + M` | exit Hyprland |
| `SUPER + Y` | Yazi file manager |
| `SUPER + D` | toggle Wofi |
| `SUPER + L` | lock |
| `SUPER + V` | toggle floating |
| `SUPER + P` | pseudo-tile |
| `SUPER + J` | toggle split |
| `SUPER + S` | scratchpad |
| `SUPER + SHIFT + S` | move window to scratchpad |
| `SUPER + 1…0` | switch workspace |
| `SUPER + SHIFT + 1…0` | move window to workspace |
| `SUPER + arrows` | move focus |
| `SUPER + LMB / RMB` | drag / resize window |
| `SUPER + scroll` | previous / next workspace |
| `PRINT` | screenshot |
| `SUPER + SHIFT + 4` | region screenshot to clipboard |
| `SUPER + SHIFT + V` | clipboard history |
| `F9` / `F10` | brightness |
| `XF86*` | volume, mute, brightness and media controls |

Keyboard layout is `us,ru` with `grp:alt_shift_toggle`.

## Idle behavior

Hypridle starts automatically and:

- Locks the session after 5 minutes.
- Turns displays off after 10 minutes.
- Re-enables displays when resumed.
- Locks before suspend and restores the display after resume.

## How the rice starts

Hyprland starts Waybar, Dunst, Awww, Hypridle, the cliphist watcher and Waypaper
without starting duplicate processes. Waypaper restores the selected wallpaper.

## Notes

- Monitor selection is automatic; add a named monitor block for custom profiles.
- The CRT scanline shader is disabled. Enable it only as a deliberate visual
  aesthetic, rather than as the default.
- Waypaper can persist its selected wallpaper back to the config in symlink mode.
- The GTK/Qt theme script auto-detects installed Catppuccin, Papirus and Bibata
  variants.
- Machine-specific shell config belongs in `~/.bashrc.local`.