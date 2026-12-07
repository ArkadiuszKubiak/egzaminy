## 🎯 Moduł 3 — najważniejsze tematy na egzamin

**Powiązane domeny:** Tools and MCPs (10,6%: MCP Server Development 2,1%, Agentic Customization 4,1%) · Claude Application Design (8,6%) · Configuration Management (4,1%) · Claude Code (3,1%) · Claude Hooks (1,0%) · Identity, Secrets and Key Management (1,6%).

Moduł 3 obejmuje łącznie ok. **20–25% egzaminu**.

### Bardzo wysokie prawdopodobieństwo

1. **Wybór typu rozszerzenia: wbudowane narzędzie, własne narzędzie, Skill czy MCP.** To był temat **oficjalnego przykładowego pytania**: wewnętrzne REST API, które ma służyć wielu aplikacjom i być utrzymywane niezależnie, wystawia się jako **serwer MCP**.
   - **MCP** — łączność z systemami zewnętrznymi, wielokrotne użycie w różnych aplikacjach.
   - **Skill** — wiedza proceduralna (instrukcje, skrypty), ładowana wtedy, gdy jest potrzebna.
   - **Własne narzędzie** — logika specyficzna dla jednej aplikacji.
   - **Wbudowane narzędzia** — nie sięgają same do dowolnych wewnętrznych API.
2. **Serwery MCP.** Prymitywy: tools (wywołuje model), resources (kontroluje aplikacja), prompts (wywołuje użytkownik). Transport: stdio lokalnie (logi na stderr!), Streamable HTTP zdalnie. Klient a serwer.
3. **CLAUDE.md i settings.json.** Hierarchia CLAUDE.md (użytkownik, projekt, podkatalogi, importy `@`). Kolejność ustawień: managed > CLI > local > project > user. `deny` wygrywa z `allow`.
4. **Zarządzanie konfiguracją.** Przypinanie wersji modelu, wersjonowanie promptów, zależności pluginów, `.mcp.json` ze zmiennymi `${VAR}` zamiast sekretów.

### Wysokie prawdopodobieństwo

5. **Funkcje Claude Code.** Tryb headless (`claude -p`, `--output-format json`), tryby uprawnień (default, acceptEdits, plan, auto, bypassPermissions), komendy slash, zarządzanie sesją (`/clear`, `/compact`), `/init`.
6. **Hooki jako zabezpieczenia.** `PreToolUse` blokuje (kod wyjścia 2, a stderr trafia do Claude). `PostToolUse` reaguje po fakcie. `Stop`, `UserPromptSubmit`, `SessionStart`. CLAUDE.md to wskazówki, hooki to egzekwowanie.
7. **Rules, Skills, Commands, Agents.** Sub-agenci w `.claude/agents/` (bez pola `tools` dziedziczą wszystkie narzędzia), skille z progressive disclosure, pluginy do dystrybucji.
8. **Sekrety i tożsamość.** Tokeny o minimalnym zakresie, OAuth dla zdalnych serwerów MCP, workload identity federation w CI, osobne klucze per środowisko.

### Typowe pułapki

- Logowanie na stdout w serwerze stdio psuje protokół.
- `PostToolUse` nie zapobiegnie destrukcyjnej akcji, bo ona już się wykonała.
- `Bash(git:*)` zezwala też na `git push --force`.
- Zmiana zestawu narzędzi lub serwerów MCP w trakcie sesji unieważnia cache promptu.
- Serwery z `.mcp.json` (zakres project) wymagają zatwierdzenia przez użytkownika.
