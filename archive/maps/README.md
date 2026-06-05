# maps/

Generated filesystem maps for navigation. **Gitignored** — machine-specific.

## Regenerate

```bash
python toolkit/update_all_maps.py
```

Or selectively:
```bash
python toolkit/update_all_maps.py --drive     # Google Drive only
python toolkit/update_all_maps.py --obsidian  # Obsidian Vault only
python toolkit/update_all_maps.py --claude    # .claude config only
```

## Files

| File | Source | Purpose |
|------|--------|---------|
| `google_drive_folder_tree.txt` | `G:\My Drive` | Folder structure for Drive navigation |
| `google_drive_file_map.txt` | `G:\My Drive` | Full file listing (7k+ files) |
| `obsidian_vault_folder_tree.txt` | `Obsidian Vault/` | Project/notes folder structure |
| `obsidian_vault_file_map.txt` | `Obsidian Vault/` | Full notes listing |
| `claude_config_folder_tree.txt` | `.claude/` | Config/commands structure |

## On another machine

Maps won't exist after clone. Run `python toolkit/update_all_maps.py` to generate.

Drive path is hardcoded to `G:\My Drive` in `toolkit/config.py` — adjust if your Drive Desktop mounts differently.
