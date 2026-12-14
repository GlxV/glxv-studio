# Comparing mockups locally

Use this when the choice depends on what the user will see, such as HUD density, hierarchy, a diagram, or control placement. Prefer an existing preview in the environment if it is adequate. For new drafts, keep scale and content consistent across options. Point out the difference under discussion. Text is enough for a conceptual decision.

## Example session

To compare a sidebar with a top bar, write two trusted UTF-8 HTML files in an authorized working directory. Each must work on its own, with styles in the document and images embedded as data if needed. Avoid scripts, navigation, links, and remote resources. Do not use private data. The preview displays each document in an isolated iframe with scripts disabled.

With Node.js 20+ installed, use the [comparison tool](../scripts/compare.cjs). In PowerShell, `$skill` points to this skill.

```powershell
node "$skill/scripts/compare.cjs" ".\rascunhos\lateral.html" ".\rascunhos\topo.html"
```

1. Start only when local visualization is relevant and permitted. The foreground process listens on `127.0.0.1` on a temporary port. The first JSON line contains the private session URL. Use it only on the local machine. Avoid including it in shared reports and logs.
2. Open the local preview in the authorized browser. Letters A through D follow file order. Record the mapping. Edit a file to refresh the display. A new revision invalidates the previous choice.
3. A selection produces a `choice` JSON line in the process output with the letter, time, and revision. Use the last event for the relevant version as the visual preference. If the user chose another approach, confirm it in conversation. A selection grants no permission to publish or change scope.
4. End your session with Ctrl+C or the controls for the process you started. It also expires after 20 minutes. The script does not save events. If the decision needs to persist, record only the chosen option and rationale.

The tool accepts two to four `.html` files of up to 512 KiB each. Check paths, encoding, and any rejected links. If the session stops or the browser cannot reach the loopback address, use an authorized static preview or describe the difference. Do not broaden the listening address. Use the comparison to choose the design. Validate behavior in the actual application.
