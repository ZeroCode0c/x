# Security

The latest main branch receives fixes. [Report a vulnerability privately](https://github.com/ZeroCode0c/x/security/advisories/new) with a minimal synthetic example. If reporting is disabled, request a private channel without posting sensitive details.

Use trusted archives and empty destinations. Extraction delegates to ouch with automatic overwrite or to unrar for RAR. Neither runs in a sandbox. Accepting sudo lets those tools modify files as root. The language preference lives in `$XDG_CONFIG_HOME/x/config.json` (default `~/.config/x/config.json`). Optional unrar installation runs the displayed package manager command after confirmation. This can download packages and use sudo. Nix enables nonfree packages for that invocation only.
