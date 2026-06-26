# Публикация Weboff Schwarzwald в VS Code Marketplace

## Предварительные требования

1. **Microsoft / Azure DevOps аккаунт** — [dev.azure.com](https://dev.azure.com)
2. **Publisher** — создайте на [marketplace.visualstudio.com/manage](https://marketplace.visualstudio.com/manage)
   - Рекомендуемый ID: `weboff` или `ilias-martis`
   - Обновите `"publisher"` в `package.json`, если ID другой
3. **Personal Access Token (PAT)**
   - Azure DevOps → User Settings → Personal access tokens
   - Scope: **Marketplace** → **Manage**
   - Сохраните токен — показывается один раз

## Сборка VSIX

```bash
cd vscode-theme/weboff-dark
npx @vscode/vsce package
# → weboff-schwarzwald-1.0.0.vsix
```

Или одной командой:

```bash
bash vscode-theme/weboff-dark/scripts/install-local.sh
```

## Локальная установка (глобально)

```bash
cursor --install-extension weboff-schwarzwald-1.0.0.vsix
# или VS Code:
code --install-extension weboff-schwarzwald-1.0.0.vsix
```

Перезагрузите окно: **Developer: Reload Window**.

## Публикация в Marketplace

```bash
cd vscode-theme/weboff-dark
npx @vscode/vsce login <publisher-id>   # вставьте PAT при запросе
npx @vscode/vsce publish
```

Или одной командой с переменной окружения:

```bash
VSCE_PAT=<your-token> npx @vscode/vsce publish -p <your-token>
```

## Обновление версии

1. Измените `"version"` в `package.json` (semver: `1.1.1`, `1.2.0`, …)
2. Добавьте запись в `CHANGELOG.md`
3. `npx @vscode/vsce publish`

## Чеклист перед первой публикацией

- [ ] `publisher` в `package.json` совпадает с Marketplace publisher ID
- [ ] `icon.png` — 128×128 PNG
- [ ] `README.md` — описание + скриншот (`preview.png`)
- [ ] `LICENSE` — MIT
- [ ] `repository.url` — публичный GitHub URL
- [ ] Тема протестирована в Cursor и VS Code

## Open VSX (Cursor / VSCodium)

Для альтернативного реестра:

```bash
npx ovsx publish weboff-schwarzwald-1.0.0.vsix -p <open-vsx-token>
```

Токен: [open-vsx.org](https://open-vsx.org) → User Settings → Access Tokens

## Глобальная тема по умолчанию (User Settings)

Добавьте в `~/Library/Application Support/Cursor/User/settings.json`:

```json
{
  "workbench.colorTheme": "Weboff Schwarzwald",
  "workbench.preferredDarkColorTheme": "Weboff Schwarzwald"
}
```

Или через UI: **Preferences: Color Theme** → **Weboff Schwarzwald** → «Set as default».
