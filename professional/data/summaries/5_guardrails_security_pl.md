## Moduł 5: Runtime Guardrails & Production Security — streszczenie z wyjaśnieniami

Cel modułu: bronić agentów używających narzędzi warstwowymi guardrailami, obroną przed prompt injection i tożsamością o najmniejszych uprawnieniach.

### 5.1 Hooki

- **Czym są:** komendy powłoki (lub prompty), które Claude Code uruchamia automatycznie przy zdarzeniach cyklu życia.
  *Dlaczego ważne:* instrukcje w CLAUDE.md model może zignorować, a hook wykona się **zawsze**, bo jest deterministyczny.
- **Zdarzenia:**
  - `PreToolUse`: przed narzędziem, może zablokować lub zatwierdzić,
  - `PostToolUse`: po sukcesie narzędzia (formatowanie, lint, log, feedback),
  - `UserPromptSubmit`: walidacja, dodanie kontekstu albo blokada promptu,
  - `Stop` / `SubagentStop`: może kazać Claude kontynuować, np. aż testy przejdą,
  - a także `PreCompact`, `SessionStart`/`SessionEnd`, `Notification`, `PermissionRequest`.
- **Konfiguracja:** w plikach ustawień (użytkownika, projektu, lokalnych, managed), z `matcher` na nazwy narzędzi (`Bash`, `Edit|Write`, `mcp__github__.*`). Hook dostaje JSON na stdin.
- **Sterowanie:**
  - kod wyjścia 0 to sukces,
  - **kod 2 to blokada**, a stderr wraca do Claude,
  - inne kody to błąd nieblokujący,
  - wyjście JSON może zwrócić decyzję `allow`/`deny`/`ask` z uzasadnieniem.
- **Hooki jako bramki zatwierdzeń:** blokada `rm -rf`, zapisu do `.env`, `git push` na `main`, narzędzi MCP produkcji. Ryzykowne akcje kierowane do `ask` (człowiek), bezpieczne zatwierdzane automatycznie, wszystko logowane do audytu.
- **Bezpieczeństwo samych hooków:** działają z pełnymi uprawnieniami użytkownika. Przeglądaj skrypty (zwłaszcza z pluginów), cytuj zmienne, waliduj wejście. Admin może dopuścić tylko hooki zarządzane.

### 5.2 Tryby uprawnień

- **Tryby:**
  - `default`: pyta przy pierwszym użyciu narzędzia,
  - `acceptEdits`: automatycznie akceptuje edycje plików,
  - `plan`: tylko analiza, bez zmian,
  - `bypassPermissions`: bez pytań, wyłącznie w izolowanym kontenerze bez sekretów i internetu,
  - auto mode: klasyfikator zatwierdza akcje niskiego ryzyka,
  - `dontAsk`: odrzuca wszystko, co nie jest wcześniej dozwolone.
  Shift+Tab przełącza tryby, a `--permission-mode` ustawia tryb dla przebiegu.
- **Reguły:** listy `allow`/`ask`/`deny`, np. `Bash(npm run test:*)`, `Read(./.env)`, `mcp__jira__create_issue`. **Deny wygrywa.** Managed settings mają najwyższy priorytet, użytkownik ich nie nadpisze, a admin może wyłączyć tryb bypass.
- **Obrona w głąb:** reguły uprawnień, hooki, sandbox (izolacja plików i sieci dla Bash), poświadczenia o najmniejszych uprawnieniach i review. Żadna pojedyncza warstwa nie wystarczy.

### 5.3 Weryfikacja przebiegów bez nadzoru

- **Bez nadzoru kontrola przenosi się do środowiska:**
  - kontener lub sandbox,
  - ograniczone narzędzia (`--allowedTools`, reguły deny),
  - limit tur i budżetu,
  - krótkotrwałe poświadczenia o wąskim zakresie,
  - blokada ruchu wychodzącego poza potrzebne hosty.
- **Weryfikuj wynik, nie deklarację:** testy, lint, typy, build, przegląd diffu, kontrola, czy testy nie zostały usunięte ani pominięte. Obowiązkowe review PR, bez pushowania na `main`.
  *Pułapka:* „agent napisał, że wszystko przechodzi” to nie dowód.
- **Ślad audytowy:** transkrypty, logi wywołań (hooki), `stream-json` do automatycznej kontroli, alerty na nietypowe akcje.

### 5.4 MCP

- **Model Context Protocol:** serwery udostępniają **narzędzia** (akcje), **zasoby** (dane) i **prompty** (szablony).
  - Transporty: stdio (lokalnie) i Streamable HTTP (zdalnie, zwykle OAuth).
  - Zakresy w Claude Code: local, project (`.mcp.json`), user.
  - Nazwy narzędzi: `mcp__<serwer>__<narzędzie>`.
- **Ryzyka:** serwer uruchamia kod i wstrzykuje treść do kontekstu. Grozi zatrucie opisów narzędzi (tool poisoning), prompt injection w wynikach, eksfiltracja danych i destrukcyjne akcje z Twoimi poświadczeniami.
- **Kontrole:**
  - tylko zaufane serwery, z allowlistą lub denylistą w managed settings,
  - tokeny o najmniejszym zakresie (read-only),
  - osobne serwery do odczytu i zapisu,
  - `ask` lub hooki dla narzędzi zapisujących,
  - wyniki jako niezaufane dane,
  - przypięte wersje.

### 5.5 Connectors

- **Connectors** łączą Claude z usługami (Drive, Slack, Jira, GitHub), zwykle jako zdalne serwery MCP z OAuth.
- **Admin a użytkownik:** admin decyduje, które connectory są dostępne. Użytkownik loguje się sam, więc Claude ma dostęp tylko do tego, do czego ma dostęp **ten użytkownik**. Uprawnienia są dziedziczone, nie podnoszone.
- **Ryzyka:** podłączone dane (wspólny dokument, mail) mogą zawierać wstrzyknięte instrukcje. Włączaj tylko potrzebne connectory, preferuj zakresy read-only, wymagaj potwierdzeń dla zapisu i przeglądaj logi audytowe.

### 5.6 Claude Tag (Claude w Slacku) i agenci wieloosobowi

- **Agent wieloosobowy (multiplayer)** działa we wspólnych przestrzeniach (kanały, wątki): wiele osób z nim rozmawia i widzi jego odpowiedzi.
- **Różnice względem asystenta jednego użytkownika:**
  - odpowiedź widzą wszyscy na kanale, więc nie wolno ujawniać danych, których część osób nie powinna widzieć,
  - instrukcje mogą pochodzić od każdego uczestnika (także gości z zewnątrz), więc rośnie powierzchnia prompt injection i socjotechniki,
  - akcje dotyczą wspólnych zasobów,
  - potrzebna jest jasna odpowiedzialność i audyt.
- **Zasady administracji:**
  - świadoma instalacja i zakres (workspace'y, kanały),
  - wybór connectorów i narzędzi dostępnych we wspólnym kontekście,
  - **własna tożsamość agenta o najmniejszych uprawnieniach** zamiast szerokich poświadczeń jednej osoby,
  - zatwierdzenia dla istotnych akcji,
  - logi audytowe i retencja zgodne z polityką firmy,
  - jasna komunikacja, co agent widzi i co może zrobić.

### Najważniejsze do zapamiętania

1. Hook jest deterministyczny, instrukcja w promptcie nie. Kod 2 w `PreToolUse` blokuje narzędzie.
2. `PreToolUse` jako bramka: deny, ask (człowiek) albo allow, z logiem audytu.
3. Deny > ask > allow. Managed settings są nadrzędne. `bypassPermissions` tylko w izolacji.
4. Bez nadzoru kontrolę zapewnia środowisko (sandbox, narzędzia, limity, poświadczenia), a wynik się weryfikuje.
5. MCP: zaufane serwery z allowlisty, najmniejsze zakresy, wyniki jako niezaufane dane, `ask` dla zapisu.
6. Connectory dziedziczą uprawnienia użytkownika. Admin decyduje o dostępności.
7. Multiplayer: wspólna widoczność i wielu nadawców instrukcji, więc agent ma własną tożsamość o najmniejszych uprawnieniach, zatwierdzenia i audyt.
