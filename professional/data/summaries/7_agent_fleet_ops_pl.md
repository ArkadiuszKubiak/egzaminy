## Moduł 7: Agent Fleet Operations for Software Delivery — streszczenie z wyjaśnieniami

Cel modułu: dobierać wzorce i kontrole do prowadzenia floty agentów programistycznych.

### 7.1 Równoległe sesje i subagenci

- **Równoległe sesje:** kilka sesji Claude Code naraz przy niezależnych zadaniach, każda w **osobnym git worktree lub gałęzi**, żeby nie nadpisywały sobie plików. Sesje w chmurze i zadania w tle działają bez Twojego terminala.
- **Subagent a sesja równoległa:**
  - subagent działa wewnątrz jednej sesji (izolowany kontekst, wynik streszczony dla rodzica) i nadaje się do zadań pobocznych typu research czy review,
  - sesja równoległa to niezależny strumień pracy (osobny feature lub bug).
- **Wąskim gardłem jest człowiek:** wybieraj zadania dobrze opisane i weryfikowalne. Nie uruchamiaj więcej sesji, niż jesteś w stanie przejrzeć.

### 7.2 Pętla informacji zwrotnej dla Claude

- **Weryfikacja czyni agenta niezawodnym:** testy, type checker, linter, build, uruchomienie aplikacji, zrzuty ekranu (automatyzacja przeglądarki), logi. Z pętlą zwrotną Claude iteruje, aż kontrola przejdzie, zamiast zgadywać.
- **Jak to zrobić:**
  - komendy wpisane w CLAUDE.md,
  - te komendy dozwolone w regułach uprawnień,
  - TDD dla jasnego celu,
  - hook `Stop`, który nie pozwala skończyć, dopóki kontrole nie przechodzą.
- **Sprawdzaj samą kontrolę:** agent nie może „zaliczyć” przez osłabienie testu (usunięcie, skip, luźniejsze typy). Przeglądaj diffy testów.

### 7.3 AI w pętli review PR

- **Role:** Claude recenzuje PR-y (poprawność, bezpieczeństwo, przypadki brzegowe, konwencje), odpowiada na komentarze i poprawia. Decyzja o merge należy do ludzi.
- **Sygnał zamiast szumu:** wytyczne review (co ważne, co pominąć, np. styl, który pilnuje linter), uszeregowane znaleziska o wysokiej pewności z odniesieniem do pliku i linii, bez zalewu drobiazgów.
- **Niezależne review:** osobna sesja ze świeżym kontekstem jest cenniejsza niż autor czytający własny kod.
- **PR-y pisane przez agentów** przechodzą te same (albo ostrzejsze) bramki review i CI. Agent nigdy nie zatwierdza ani nie merguje własnego PR.

### 7.4 GitHub Actions i Code Review

- **Claude Code GitHub Actions:** aplikacja GitHub (`/install-github-app`) i workflow `anthropics/claude-code-action`. Wzmianka `@claude` w issue lub PR prosi o implementację, odpowiedź lub poprawkę. Działa na runnerach GitHub.
- **Konfiguracja:**
  - klucz API w **sekretach repozytorium lub organizacji**, nigdy w pliku workflow,
  - minimalne `permissions` tokena,
  - dozwolone narzędzia i limit tur,
  - CLAUDE.md z konwencjami projektu.
- **Automatyczny Code Review:** automatyczne recenzje PR, dostrajane wytycznymi repozytorium. To dodatkowy recenzent, a nie zamiennik wymaganej akceptacji człowieka i CI.
- **Koszt:** wyzwalanie tylko na istotne zdarzenia (etykiety, wzmianki, ścieżki), limit tur, model i `effort` dobrane do workflow, monitoring wydatków per repozytorium.

### 7.5 Zadania harmonogramowane i headless

- **Headless:** `claude -p "..."` działa nieinteraktywnie.
  - `--output-format json`/`stream-json` daje wynik do przetworzenia przez maszynę,
  - `--allowedTools`/`--disallowedTools`, `--permission-mode` i `--max-turns` ograniczają zachowanie,
  - skrypty i CI reagują na kod wyjścia i JSON.
  Agent SDK to ten sam harness w formie biblioteki.
- **Bez nadzoru, czyli w kontrolowanym środowisku:** sandbox, krótkotrwałe poświadczenia o wąskim zakresie, ograniczona sieć, wynik jako PR lub raport (nigdy push na chronioną gałąź), logi do audytu.

### 7.6 Sterowanie długimi sesjami

- **Przerywaj wcześnie:** Esc zatrzymuje i pozwala skorygować kierunek. Podwójny Esc albo `/rewind` przywraca wcześniejszy checkpoint kodu i rozmowy.
- **Najpierw plan:** tryb `plan` przy dużych zmianach, uzgodnienie planu, potem wykonanie. Lista zadań przy pracy wieloetapowej.
- **Kontekst:**
  - `/clear` między niepowiązanymi zadaniami,
  - `/compact` (z instrukcją, co zachować), gdy kontekst urośnie,
  - `/context` pokazuje zużycie,
  - trwała wiedza w CLAUDE.md lub notatkach.
- **Konkret:** cele, ograniczenia, ścieżki, kryteria akceptacji. Ogranicza to dryf w długiej sesji.

### 7.7 Zarządzanie customizacjami

- **Warstwy:**
  1. managed (polityka firmowa),
  2. użytkownik (`~/.claude/`),
  3. projekt (`.claude/settings.json`, `CLAUDE.md`, `.claude/agents|skills|commands/`, `.mcp.json`),
  4. lokalne (`.claude/settings.local.json`, poza repozytorium).
  Managed jest nadrzędne, a deny wygrywa.
- **Zarządzanie jak kodem:** customizacje projektu w repozytorium, review przez PR (np. CODEOWNERS na `.claude/`), pluginy z zatwierdzonych marketplace'ów, allowlista serwerów MCP i hooków, przypięte wersje.
- **Unikaj rozrostu:** nakładające się skille, komendy i agenci mylą ludzi i model. Konsoliduj, przypisz właścicieli, usuwaj nieużywane.

### 7.8 Praca cykliczna w harmonogramie

- **Dobre zadania:** aktualizacje zależności, triage niestabilnych testów, nocne skany bezpieczeństwa, szkice release notes, raporty o starych zgłoszeniach, wykrywanie nieaktualnej dokumentacji.
- **Mechanizmy:** cron w CI z `claude -p`, GitHub Actions `schedule`, zadania harmonogramowane w chmurze (`/schedule`), harmonogramy Managed Agents.
- **Projekt zadania:**
  - idempotentne zadanie z jasnym wynikiem (PR, issue, raport),
  - ograniczony zakres i budżet,
  - powiadomienia tylko wtedy, gdy trzeba działać,
  - monitoring każdego przebiegu,
  - właściciel, który przegląda wyniki.

### Najważniejsze do zapamiętania

1. Równoległe sesje w osobnych worktree. Subagenci do zadań pobocznych w jednej sesji. Limitem jest Twoje review.
2. Pętla zwrotna (testy, typy, build, zrzuty ekranu) to najsilniejsza dźwignia jakości. Pilnuj, żeby agent nie osłabiał testów.
3. AI w review: wysokiej pewności znaleziska z liniami. Ludzie odpowiadają za merge, a agent nie zatwierdza własnego PR.
4. GitHub Actions: sekrety w secrets, minimalne uprawnienia tokena, limity tur, wyzwalanie tylko na istotne zdarzenia.
5. Headless: `-p`, JSON, `--allowedTools`, `--max-turns`. Wynik jako PR lub raport.
6. Długie sesje: Esc, `/rewind`, plan mode, `/clear`, `/compact`, CLAUDE.md.
7. Customizacje: warstwy z managed na górze, review jak kod, bez rozrostu. Praca cykliczna: idempotentna, ograniczona, monitorowana, z właścicielem.
