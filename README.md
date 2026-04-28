# mcp-pollinations

MCP-сервер, который превращает [pollinations.ai](https://pollinations.ai) в инструмент для Claude Desktop, Claude Code, VS Code Copilot, Cursor и любого другого MCP-клиента.

Pollinations — **бесплатный API без ключей и регистрации** для генерации изображений и текста. Этот MCP сервер позволяет LLM рисовать картинки прямо из чата.

## Возможности

| Tool | Описание |
|------|----------|
| `generate_image` | Сгенерировать изображение по промпту |
| `generate_text` | Текстовая генерация через pollinations text endpoint |
| `list_models` | Список доступных image-моделей |

## Установка и подключение

```bash
git clone https://github.com/setmpp/mcp-pollinations
cd mcp-pollinations
uv sync
```

### Claude Desktop

`claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "pollinations": {
      "command": "uv",
      "args": ["--directory", "/abs/path/to/mcp-pollinations", "run", "python", "-m", "mcp_pollinations"]
    }
  }
}
```

### VS Code Copilot Chat

`.vscode/mcp.json`:
```json
{
  "servers": {
    "pollinations": {
      "command": "uv",
      "args": ["--directory", "${workspaceFolder}", "run", "python", "-m", "mcp_pollinations"]
    }
  }
}
```

### Cursor

Cursor → Settings → MCP → Add new global MCP server.

## Пример использования

В Claude:
> Generate an image of a serene mountain landscape with aurora borealis. Save to `~/Desktop/aurora.jpg`.

LLM сам вызовет `generate_image` с нужными параметрами, дождётся файла и покажет путь.

## Параметры `generate_image`

```
prompt: str               # описание изображения
output_path: str          # куда сохранить (абсолютный путь)
model: str = "flux"       # flux | turbo | flux-realism | ...
width: int = 1024
height: int = 1024
seed: int | None = None
enhance: bool = True
nologo: bool = False
```

## Лицензия

[MIT](LICENSE)
