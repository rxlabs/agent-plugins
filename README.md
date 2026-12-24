# Agent plugins

I use this plugin to bring my [Pi skills and instructions](https://github.com/razor-x/dotfiles) to Claude Code and Codex.

## Claude Code

```text
/plugin install razor-x --marketplace rxlabs/agent-plugins
```

On the web, add `rxlabs/agent-plugins` under [Customize > Plugins](https://claude.ai/customize/plugins) and install `razor-x`.

## Codex

```sh
codex plugin marketplace add rxlabs/agent-plugins
codex plugin add razor-x@razor-x-plugins
```

## Sync

Run `just sync` to pull in dotfiles changes before the next daily sync.
