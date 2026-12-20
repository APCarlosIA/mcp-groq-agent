# Capturas

Falta `inspector.png` (el MCP Inspector mostrando las herramientas del servidor).

Para generarla, desde la raíz del proyecto y con el entorno virtual activado:

```bash
npx @modelcontextprotocol/inspector python -m agente_mcp.servidor
```

Abre la dirección que muestra la terminal, conecta, lista las herramientas, guarda la captura como
`docs/img/inspector.png` y añade esta línea al [README principal](../../README.md), en la sección *Demo*:

```markdown
![MCP Inspector mostrando las herramientas del servidor](docs/img/inspector.png)
```
