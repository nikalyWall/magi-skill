[← MAGI](../README.ru.md) · [English guide](../README.md#installation) · [Скачать magi.zip](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip)

# Установка MAGI

| Где нужен совет | Что выбрать |
|---|---|
| В одном разговоре с любым чат-ботом | [Скопировать текст](#chat) |
| В Claude.ai или ChatGPT | [Импорт через интерфейс](#cloud) |
| В Codex, Claude Code, Antigravity и других локальных агентах | [Команда в терминале](#cli) или [копирование папки](#manual) |
| Только в одном проекте, например у всей команды | Папка проекта с [нужным путём](#paths). Публикуй в Git только общую инструкцию, без личных примеров |

Используй **один способ для каждой среды**. Сначала прочитай [SKILL.md](../skills/magi/SKILL.md). Если уже есть другой скилл `magi`, сделай резервную копию за пределами каталогов скиллов.

<a id="chat"></a>
## Любой чат без установки

1. Открой [magi.txt](../downloads/magi.txt) и нажми кнопку копирования содержимого файла на GitHub. Есть и [прямая ссылка на текст](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.txt).
2. Вставь инструкцию в начало нового чата. Ниже опиши дилемму на своём языке. Английский текст инструкции можно оставить как есть. Если у сервиса есть инструкции проекта, можно сохранить текст там, в отдельном проекте для решений.
3. Проверь первый ответ. Для понятной дилеммы в начале будут итог и голоса. Для пустого вызова ожидай приглашение описать выбор.

Это подходит и для моделей без поддержки Agent Skills. Наличие поиска, длина контекста и качество выполнения инструкций зависят от модели.

<a id="cloud"></a>
## Claude.ai и ChatGPT

**Claude.ai.** Скачай [magi.zip](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip) без распаковки. В [Plugins](https://claude.ai/plugins) выбери **Add → Upload plugin** и укажи архив. Если в боковом меню есть **Customize**, путь такой — **Customize → Skills → + → Create skill → Upload a skill**. Убедись, что MAGI доступен в новом чате. Для работы со скиллами Claude может требовать включённую функцию выполнения кода. Учитывай правила организации. [Импорт в Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Структура ZIP](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

**ChatGPT.** Если доступен раздел **Skills**, открой **Add → Upload from your computer**. Используй формат, указанный загрузчиком. В репозитории есть [пакет ZIP](../downloads/magi.zip) и [отдельный SKILL.md](../skills/magi/SKILL.md). Проверь результат сканирования, затем выбери скилл через `@` в новом чате. Доступ зависит от аккаунта и настроек рабочего пространства. Если загрузки нет или формат отличается, используй [текстовый вариант](#chat). [Справка ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Вызов скиллов](https://learn.chatgpt.com/docs/build-skills).

Кнопка **Code → Download ZIP** на главной странице GitHub скачивает весь репозиторий. Для импорта скилла нужен именно **magi.zip** с одной папкой `magi/` внутри.

<a id="cli"></a>
## Установка командой

Понадобятся [Node.js с npx](https://nodejs.org/) и [Git](https://git-scm.com/downloads). Открой терминал в корне проекта. Команды одинаковые в macOS, Linux и PowerShell. Утилита [Skills CLI](https://github.com/vercel-labs/skills) запускается через `npx`, может запросить установку пакета `skills` и обращается к внешним сервисам для аудита и телеметрии. Вариант без установщика описан [ниже](#manual).

Проверить, что в источнике есть `magi`, до копирования файлов можно так.

```sh
npx skills add nikalyWall/magi-skill --list
```

**Выбери одну строку** для своего агента. `--project` ограничивает установку текущим проектом, `--copy` создаёт обычную копию.

```sh
npx skills add nikalyWall/magi-skill --skill magi -a codex --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a claude-code --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a antigravity --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a cursor --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a github-copilot --project --copy
npx skills add nikalyWall/magi-skill --skill magi -a opencode --project --copy
```

Для личной установки во всех проектах замени `--project` на `--global`. Можно выбрать несколько агентов одной командой.

```sh
npx skills add nikalyWall/magi-skill --skill magi -a codex claude-code antigravity --global --copy
```

**Пример результата.** Ниже показан фрагмент вывода при локальной проверке проектной установки сразу для шести агентов. Пять из них используют общую папку. Для Claude Code создаётся отдельная копия. Версии CLI могут выводить другие строки.

![Вывод Skills CLI. Копии скилла попали в .agents/skills/magi и .claude/skills/magi, установка завершена.](images/install.png)

<a id="paths"></a>
## Пути и команды вызова

В таблице указаны подходящие пути для **ручного копирования**. Выбери один столбец. `~` обозначает домашнюю папку, в проводнике Windows введи `%USERPROFILE%`. Пути проекта отсчитываются от его корня. В общей папке `.agents/skills` скилл может стать виден сразу нескольким агентам.

| Среда и официальная документация | Только проект | Лично для всех проектов | Как вызвать |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/magi/` | `~/.agents/skills/magi/` | `$magi` или выбери в `/skills` в CLI |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/magi/` | `~/.claude/skills/magi/` | `/magi` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/magi/` | `~/.gemini/config/skills/magi/` | `/magi` или попроси применить `magi` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/magi/` | `~/.cursor/skills/magi/` | Попроси агента применить `magi` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.github/skills/magi/` | `~/.copilot/skills/magi/` | Попроси агент в чате применить `magi` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/magi/` | `~/.config/opencode/skills/magi/` | Попроси загрузить скилл `magi` |

В актуальных версиях Antigravity App и CLI есть также общий личный путь `~/.agents/skills/`. При совпадении имён приоритет у `~/.gemini/config/skills/`. Проектный `.agent/skills/` поддерживается для совместимости. При автоматической установке ориентируйся на сводку CLI. Для Cursor, Copilot и OpenCode установщик тоже может выбрать `.agents/skills/`. [Поддерживаемые агенты CLI](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

Если агент работает на сервере, в контейнере или в облачной сессии, домашняя папка на твоём компьютере может быть ему недоступна. Установи скилл в поддерживаемом месте внутри этой среды или используй импорт в аккаунт.

<a id="manual"></a>
## Ручная установка без Node.js

Скачай [magi.zip](https://raw.githubusercontent.com/nikalyWall/magi-skill/main/downloads/magi.zip), распакуй и перенеси **одну папку** `magi` в нужный каталог. В Finder скрытые папки можно показать сочетанием `⌘ ⇧ .`, перейти по пути — `⌘ ⇧ G`. Или скопируй папку [skills/magi](../skills/magi/) из клона репозитория.

Для Codex в одном проекте дерево должно выглядеть так.

```text
my-project/
└── .agents/
    └── skills/
        └── magi/
            ├── SKILL.md
            ├── LICENSE.txt
            └── agents/
                └── openai.yaml
```

**macOS и Linux.** Находясь в корне проекта, укажи путь до скачанного архива. Для Claude Code замени `.agents` на `.claude`.

```sh
mkdir -p .agents/skills
unzip -n "$HOME/Downloads/magi.zip" -d .agents/skills
test -f .agents/skills/magi/SKILL.md && echo "MAGI OK"
```

**Windows PowerShell.** Если загрузки хранятся в другом месте, замени путь к архиву.

```powershell
$target = ".agents/skills"
if (Test-Path "$target/magi") { throw "magi already exists" }
Expand-Archive -LiteralPath "$HOME/Downloads/magi.zip" -DestinationPath $target
Test-Path "$target/magi/SKILL.md"
```

Для другого агента, поддерживающего [Agent Skills](https://agentskills.io/specification), найди в его документации каталог скиллов и помести туда `magi/`. Для среды без скиллов используй [текст](#chat). Не затирай существующие инструкции проекта.

## Проверка после установки

Открой новый диалог в нужном проекте. Выбери MAGI и отправь тест.

> С другом делаем подкаст. Он хочет стать постоянным соведущим со следующей записи. Мне нравится вести одному. Пока я ничего не обещал. Брать его или сохранить сольный формат?

Проверь, что ответ содержит поимённые голоса, одно предложение и альтернативу, условия пересмотра и маленький шаг со сроком. Итог может отличаться между моделями. Спроси «Что значит обратимый шаг?» — ожидается короткое пояснение. [Дополнительные проверки](testing.md).

| Проблема | Что проверить |
|---|---|
| Скилла нет в списке | Проверь регистр `SKILL.md` и отсутствие двойной вложенности `magi/magi/`. Перезапусти клиент, открой нужный проект. В Claude Code попробуй `/reload-skills`. |
| Видны две копии | Найди проектную и личную версии. Оставь одну. Сохрани локальные правки отдельно. |
| Есть общий совет без голосов | Вызови скилл явно с конкретным выбором, проверь ограничения организации и режим агента. |
| Ответ на другом языке | Убедись, что установлена версия 1.1.0 или новее. Открой новый чат и добавь к команде вопрос на своём языке. Проверь, нет ли в настройках агента обязательного языка ответа. |
| Не скачивается ZIP или не работает `npx` | Скачай весь репозиторий через GitHub и скопируй только `skills/magi/`. |
| Нет проверки актуальных фактов | Проверь наличие поиска у модели. Скилл сам не выдаёт сетевые разрешения. |

## Обновление и удаление

При ручной установке сначала перенеси старую папку `magi` за пределы каталогов скиллов. Для обновления поставь свежую копию и проверь её в новом чате. Для удаления достаточно оставить папку за пределами каталогов. В облачной библиотеке отключи или удали скилл через тот же интерфейс. Существующая история сообщений сохраняется по правилам сервиса.

Если использовал [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), проверь область установки. Для личной версии добавь `-g` к соответствующей команде. Сверяй пути перед подтверждением, особенно для общей папки.

```sh
# Список в проекте
npx skills list

# Обновить только MAGI
npx skills update magi

# Или удалить MAGI из выбранной среды, здесь для примера Codex
npx skills remove magi --agent codex
```
