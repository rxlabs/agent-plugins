# Agent plugins

I use the `razor-x` plugin to bring my skills and instructions from
[my dotfiles](https://github.com/razor-x/dotfiles) to Claude Code and Codex.
It includes my writing, engineering, collaboration, and pull request conventions.
A `SessionStart` hook reads [the instructions](plugin/instructions.md) into each session.
Some skills assume you have my local tools or editor setup.

## Claude Code

```text
/plugin install razor-x --marketplace rxlabs/agent-plugins
```

For cloud sessions, add `rxlabs/agent-plugins` as a marketplace under
[Customize > Plugins](https://claude.ai/customize/plugins),
install `razor-x`, and start a new session.

## Codex

```sh
codex plugin marketplace add rxlabs/agent-plugins
codex plugin add razor-x@razor-x-plugins
```

## Sync

GitHub Actions runs chezmoi daily against a temporary home directory.
It skips setup scripts and omits my local tool and Git settings.
Change the [source instructions](https://github.com/razor-x/dotfiles/tree/main/home/.chezmoitemplates/pi)
or [skills](https://github.com/razor-x/dotfiles/tree/main/home/dot_config/pi/skills) in the dotfiles repository.
Run `just sync` here to publish changes without waiting for the next scheduled run.

See [third-party notices](plugin/licenses/README.md) for skill sources and licenses.
