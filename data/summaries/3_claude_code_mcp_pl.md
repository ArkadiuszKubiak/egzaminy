## Moduł 3: Claude Code, MCP & Integration — streszczenie z wyjaśnieniami

Moduł pokazuje, jak uczynić integrację z Claude konfigurowalną, współdzieloną w zespole i bezpieczną przy podłączaniu do prawdziwych systemów: workflow w Claude Code, uprawnienia, konfiguracja, kontekst projektu, hooki, sub-agenci, skille, pluginy oraz MCP.

### Workflow: Explore → Plan → Code (→ Commit)

- Najpierw Claude **czyta** odpowiednie pliki bez edycji, potem przygotowuje **plan** (plan mode), Ty go przeglądasz, dopiero potem **implementacja** i weryfikacja (testy, lintery), na końcu commit.
- *Dlaczego:* pominięcie eksploracji i planowania prowadzi do rozwiązywania złego problemu.
- Największa dźwignia jakości: **daj Claude sposób na weryfikację** (testy, zrzuty ekranu, oczekiwany wynik).

### Tryby uprawnień (Permission Modes)

- **default** — pyta przed edycjami i ryzykownymi komendami.
- **acceptEdits** — automatycznie akceptuje edycje plików, o resztę pyta.
- **plan** — tylko analiza i planowanie, bez zmian.
- **auto** — klasyfikator automatycznie zatwierdza/blokuje akcje.
- **bypassPermissions** — pomija pytania; **tylko w odizolowanym sandboxie/kontenerze**.
- Reguły `allow` / `ask` / `deny` w ustawieniach, np. `Bash(npm test:*)`. **Deny wygrywa** z allow.

### Hierarchia ustawień

- Od najwyższego priorytetu: **managed/enterprise policy** → argumenty CLI → `.claude/settings.local.json` (lokalne, osobiste, w `.gitignore`) → `.claude/settings.json` (projektowe, w repo, wspólne) → `~/.claude/settings.json` (użytkownika).
- *Dlaczego:* organizacja może wymusić zasady, których użytkownik nie nadpisze.

### Gdzie postawić bramkę przeglądu przez człowieka

- Tam, gdzie błąd jest **drogi lub nieodwracalny**: merge, deploy, usuwanie danych, wysyłka na zewnątrz, wydawanie pieniędzy.
- Kroki tanie i odwracalne można automatyzować. Bramki **wymuszaj** uprawnieniami i hookami, nie tylko instrukcją w prompcie.

### Trwały kontekst projektu: CLAUDE.md

- Ładowany automatycznie na starcie sesji. Lokalizacje: `~/.claude/CLAUDE.md` (użytkownik, wszystkie projekty), `./CLAUDE.md` (projekt, w repo, dla zespołu), wersje lokalne (osobiste), CLAUDE.md w podkatalogach (ładowane przy pracy w nich). Import innych plików przez `@ścieżka`.
- Treść: komendy build/test, styl kodu, architektura, pułapki. **Zwięźle** — każda linia kosztuje kontekst w każdej sesji. `/init` generuje plik startowy.

### Pliki reguł

- `.claude/rules/*.md` — modułowe instrukcje tematyczne, mogą być ograniczone do ścieżek (glob we frontmatter), więc ładują się tylko gdy są istotne.

### Hooki

- Komendy (lub prompty) uruchamiane **deterministycznie** przez harness w zdarzeniach cyklu życia: `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `Stop`, `SubagentStop`, `SessionStart`, `PreCompact`, `Notification`.
- Do rzeczy, które muszą dziać się **zawsze**: formatowanie po edycji, blokada edycji chronionych plików, testy, audyt. `PreToolUse` może **zablokować** wywołanie narzędzia.
- *Kluczowe rozróżnienie:* CLAUDE.md to wskazówki, **hooki to egzekwowanie**.

### Sub-agenci

- Zdefiniowani w `.claude/agents/*.md` (frontmatter: nazwa, opis, narzędzia, model), z **własnym oknem kontekstu**, promptem i ograniczonymi narzędziami.
- Korzyści: izolacja kontekstu, równoległość, zasada najmniejszych uprawnień, tańsze modele do prostych zadań. Zwracają skrót do agenta głównego.

### Skille

- Folder z `SKILL.md` (frontmatter `name`, `description` + instrukcje) i opcjonalnymi skryptami/zasobami.
- **Progressive disclosure:** w kontekście siedzi tylko nazwa i opis; pełna treść ładuje się, gdy jest potrzebna. Działa w Claude Code, API i aplikacjach Claude.

### Komendy i pluginy

- Slash commands: pliki markdown z promptem, wywoływane `/nazwa`, z `$ARGUMENTS`.
- **Pluginy** pakują komendy, skille, sub-agentów, hooki i serwery MCP do dystrybucji przez marketplace.

### Budowa serwera MCP

- **Model Context Protocol** — otwarty standard łączenia aplikacji AI (hosty/klienci) z systemami zewnętrznymi (serwery).
- Prymitywy serwera: **tools** (akcje wywoływane przez model), **resources** (dane kontrolowane przez aplikację), **prompts** (szablony wywoływane przez użytkownika).
- SDK: Python (`FastMCP`), TypeScript. Dobre opisy i schematy narzędzi są równie ważne jak przy zwykłym tool use; waliduj wejście, zwracaj zwięzłe wyniki i czytelne błędy.

### Transport MCP

- **stdio** — lokalny podproces, komunikacja przez stdin/stdout; proste narzędzia lokalne.
- **Streamable HTTP** — serwery zdalne (następca starszego HTTP+SSE); wielu klientów, autoryzacja OAuth.

### Prompt caching a narzędzia

- Definicje narzędzi są na początku promptu (tools → system → messages). Utrzymuj **stabilną, deterministyczną listę narzędzi** — dodawanie/usuwanie serwerów MCP w trakcie sesji unieważnia cache.

### RAG — dwie formy

- **Pre-retrieval (klasyczny RAG):** wyszukaj fragmenty i wstrzyknij je do promptu przed wywołaniem. Contextual retrieval (kontekst w chunkach, hybryda BM25 + embeddingi, reranking) poprawia trafność.
- **Retrieval agentowy:** model dostaje narzędzia wyszukiwania/odczytu (lub zasoby MCP) i sam pobiera, czego potrzebuje.

### Zakres konfiguracji MCP

- **local** (domyślny, osobisty, bieżący projekt), **project** (`.mcp.json` w repo, wspólny dla zespołu — użytkownicy go zatwierdzają), **user** (wszystkie Twoje projekty). `claude mcp add --scope ...`. Sekrety w zmiennych środowiskowych, nigdy w repo.

### Uprawnienia na poziomie narzędzi MCP

- Reguły mogą wskazywać pojedyncze narzędzia: `mcp__<serwer>__<narzędzie>` — zezwalaj na odczyt, wymagaj zgody lub blokuj destrukcyjne. Zasada najmniejszych uprawnień.

### GitHub MCP — przykład uwierzytelnienia

- Token o **minimalnym zakresie** (fine-grained PAT lub OAuth), przekazany przez zmienną środowiskową/sejf, nie w kodzie; preferuj zdalny serwer z OAuth; ogranicz włączone narzędzia (np. tylko odczyt).

### Uwierzytelnianie w przedsiębiorstwie

- SSO/OAuth dla ludzi, konta serwisowe i **workload identity federation** dla maszyn (krótkotrwałe tokeny zamiast długowiecznych kluczy), menedżery sekretów, rotacja kluczy, osobne klucze/workspace per środowisko, logi audytowe.

### Wymagania wdrożeń regulowanych

- Rezydencja danych (`inference_geo`, regiony chmury), zero data retention, HIPAA/BAA, managed settings, kontrola ruchu wychodzącego, ścieżki audytu, akceptacja człowieka dla wrażliwych akcji, Bedrock/Vertex/Foundry w ramach istniejących umów chmurowych.

### Case study: modernizacja kodu

- Najpierw **zrozum** legacy (eksploracja, dokumentacja, mapa zależności), napisz **testy charakteryzujące** zachowanie, migruj **przyrostowo** małymi, przeglądanymi krokami, weryfikuj testami po każdym kroku, człowiek przegląda PR-y.

### Najważniejsze do zapamiętania

1. Explore → Plan → Code; daj Claude sposób na weryfikację.
2. `bypassPermissions` tylko w odizolowanym sandboxie; deny > allow.
3. Managed policy > CLI > local > project > user.
4. CLAUDE.md = wskazówki (zwięzłe); hooki = egzekwowanie.
5. Sub-agenci = izolacja kontekstu + najmniejsze uprawnienia.
6. Skille = progressive disclosure; pluginy = dystrybucja.
7. MCP: tools / resources / prompts; stdio lokalnie, Streamable HTTP zdalnie.
8. `.mcp.json` = zakres project; sekrety w zmiennych środowiskowych; uprawnienia per narzędzie MCP.
