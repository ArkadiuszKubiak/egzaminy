## 🎯 Moduł 7 — najważniejsze tematy na egzamin

**Domena egzaminu:** Agent Fleet Operations for Software Delivery. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Pętla informacji zwrotnej

**Scenariusz:** Claude często oddaje kod, który się kompiluje, ale nie działa w runtime.

**Poprawna odpowiedź:** daj agentowi sposób **samodzielnego sprawdzania** swojej pracy:
- komendy testów, typów, lintera i buildu **wpisane w CLAUDE.md** („przed zakończeniem uruchom `npm test` i `npm run typecheck`”),
- te komendy **dozwolone w uprawnieniach** (żeby nie pytał za każdym razem),
- **TDD**: najpierw test opisujący oczekiwane zachowanie,
- **zrzuty ekranu** przez automatyzację przeglądarki (np. Playwright MCP) dla UI,
- **hook `Stop`**, który uruchamia testy i blokuje zakończenie (kod 2), dopóki nie przechodzą (z limitem iteracji).

**Sprawdzaj samą kontrolę:** agent nie może „zaliczyć” przez osłabienie testów (usunięcie, skip, luźniejsze asercje). Diffy testów przegląda się osobno, a CI może blokować usunięte testy i nowe skipy.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Poproś, żeby sprawdził kod w myślach”**: bez uruchomienia to dalej zgadywanie.
- **„Najdroższy model i max `effort`”**: drożej, a dalej bez weryfikacji.
- **„Człowiek przegląda każdą linię przed zapisem”**: nie skaluje się.

**Jak rozpoznać:** „kod nie działa”, „agent zgaduje”, „jakość” → pętla zwrotna. To najczęstsza poprawna odpowiedź w tej domenie.

---

#### 2. Równoległość: worktree i subagenci

**Scenariusz:** trzy sesje Claude Code naprawiają trzy bugi w tym samym repozytorium i nadpisują sobie zmiany.

**Poprawna odpowiedź:**
- **osobny git worktree / gałąź per sesja**: izolowany katalog roboczy, a scalanie przez PR,

```bash
git worktree add ../bug-123 -b fix/bug-123
```

- **subagenci** do zadań pobocznych **wewnątrz** jednej sesji (research, review), bo mają własny kontekst i zwracają streszczenie,
- **wąskim gardłem jest review człowieka**: uruchamiaj tyle sesji, ile jesteś w stanie przejrzeć, i wybieraj zadania dobrze opisane i weryfikowalne.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Powiedz sesjom w prompcie, których plików nie ruszać”**: prośba nie izoluje stanu.
- **„Jedna sesja ze wszystkimi bugami”**: traci równoległość i zaśmieca kontekst.
- **„12 sesji naraz = 4× więcej PR-ów”**: review się zatyka.

**Jak rozpoznać:** „sesje sobie przeszkadzają” → worktree. „Zadanie poboczne w trakcie” → subagent. „Więcej sesji, mniej efektu” → review jest limitem.

---

#### 3. Headless i harmonogram

**Scenariusz:** skrypt CI ma co noc uruchamiać Claude, który sprawdza nieaktualną dokumentację i otwiera PR z poprawkami.

**Poprawna odpowiedź:**

```bash
claude -p "Find outdated docs vs code and open a PR with fixes" \
  --output-format json \
  --allowedTools "Read,Grep,Glob,Edit,Bash(git:*),Bash(gh pr create:*)" \
  --max-turns 30
```

- **`-p`**: tryb nieinteraktywny,
- **`--output-format json`** (lub `stream-json`): wynik do parsowania przez skrypt,
- **`--allowedTools`**: tylko potrzebne narzędzia,
- **`--max-turns`**: limit tur i kosztu,
- **`--permission-mode`**: jawny tryb, bo nie ma kogo zapytać.

Do tego: **sandbox**, **krótkotrwałe poświadczenia**, **wynik jako PR lub raport** (nigdy push na `main`), **właściciel** i **monitoring** przebiegów. Gdy budujesz własną usługę, **Agent SDK** daje ten sam harness jako bibliotekę (hooki, callbacki uprawnień, strumień zdarzeń).

**Dlaczego błędne odpowiedzi są błędne:**
- **„`--dangerously-skip-permissions` + długi prompt z zakazami”**: brak kontroli.
- **„Parsowanie kolorowego wyjścia terminala grepem”**: kruche.
- **„Cron na laptopie jednego programisty”**: zależy od jednej maszyny.

**Jak rozpoznać:** „skrypt”, „CI”, „co noc” → `-p` + JSON + `--allowedTools` + `--max-turns` + PR.

---

#### 4. GitHub Actions

**Scenariusz:** zespół chce, żeby wzmianka `@claude` w issue lub PR uruchamiała Claude, który implementuje zmianę.

**Poprawna odpowiedź:**

```yaml
on:
  issue_comment:
    types: [created]
permissions:
  contents: write
  pull-requests: write
  issues: write
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

- **klucz w `secrets`**, nigdy w pliku YAML (nawet w prywatnym repo),
- **minimalne `permissions` tokena**: tylko to, czego workflow potrzebuje,
- **wyzwalanie na istotne zdarzenia** (wzmianka, etykieta, ścieżki), a nie każdy push,
- **limit tur**, model i `effort` dobrane do workflow,
- **zaufani autorzy**: w publicznym repo komentarze od obcych to ryzyko prompt injection.

**Dlaczego błędne odpowiedzi są błędne:**
- **„`permissions: write-all`, żeby nie było błędów”**: nadmierne uprawnienia.
- **„Uruchamiaj na każdy push do każdej gałęzi”**: koszt bez sensu.
- **„Self-hosted runner, bo wtedy model jest darmowy”**: runner nie zmienia kosztu tokenów.

**Jak rozpoznać:** „klucz”, „YAML” → secrets. „Uprawnienia” → minimalne. „Koszt Actions” → wyzwalanie + limity.

---

#### 5. Governance customizacji

**Scenariusz:** w monorepo jest 70 komend i 40 skilli, wiele się pokrywa. Firma chce też, żeby wszyscy używali tylko zatwierdzonych serwerów MCP.

**Poprawna odpowiedź:**
- **warstwy ustawień**: managed (polityka firmy) > … > użytkownik / projekt / lokalne. Managed nie da się nadpisać, a **deny wygrywa**,
- **customizacje projektu w repozytorium** (`.claude/skills`, `.claude/agents`, `.claude/commands`, hooki), przeglądane przez PR, z właścicielami (np. **CODEOWNERS na `.claude/`**),
- **managed settings**: allowlista serwerów MCP i zatwierdzonych marketplace'ów pluginów,
- **unikanie rozrostu**: konsolidacja nakładających się skilli, właściciele, usuwanie nieużywanych, precyzyjne opisy.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Strona na wiki z listą zatwierdzonych serwerów”**: brak egzekwowania.
- **„Zablokować `.claude/` w ogóle”**: tracisz wartość.
- **„Dodajmy 30 nowych komend na brakujące przypadki”**: pogłębia chaos.

**Jak rozpoznać:** „cała firma”, „tylko zatwierdzone” → managed settings. „Bałagan w skillach” → konsolidacja + właściciele.

---

### Wysokie prawdopodobieństwo

#### 6. AI w review PR

**Scenariusz:** recenzje Claude mają po 30 komentarzy, głównie o stylu, i programiści je ignorują.

**Poprawna odpowiedź:** wytyczne review: pomijaj styl, którego pilnuje linter, zgłaszaj **mało, ale ważnych, uszeregowanych znalezisk z plikiem i linią**. Niezależna sesja (świeży kontekst) recenzuje lepiej niż autor. PR-y agentów przechodzą te same bramki (CI, wymagane review), a **agent nigdy nie zatwierdza własnego PR**. Automatyczny Code Review to dodatkowy recenzent, a nie zamiennik akceptacji człowieka.

**Pułapka:** agent mergujący własne PR-y „gdy CI jest zielone”.

#### 7. Sterowanie długimi sesjami

**Scenariusz:** sesja otwarta od trzech dni jest wolna, droga i odwołuje się do nieaktualnych decyzji.

**Poprawna odpowiedź:**
- **Esc** wcześnie, gdy kierunek jest zły,
- **`/rewind`** (lub podwójny Esc) do checkpointu sprzed złych edycji,
- **tryb `plan`** przed dużymi zmianami,
- **`/clear`** między niepowiązanymi zadaniami,
- **`/compact`** z instrukcją, co zachować, w długim zadaniu,
- trwała wiedza w **CLAUDE.md**, a nie w historii czatu.

**Pułapka:** `git reset --hard`, gdy wystarczy `/rewind` (traci inne niezacommitowane zmiany).

#### 8. Dobór zadań cyklicznych

**Scenariusz:** nocny agent co noc wysyła wiadomość na Slack, nawet gdy nic się nie zmieniło. Kanał jest wyciszony.

**Poprawna odpowiedź:** dobre zadanie cykliczne jest **idempotentne** (ponowny przebieg aktualizuje istniejący PR na stałej gałęzi zamiast tworzyć duplikat), ma **jasny wynik** (PR, issue, raport) i **ograniczony zakres**, **powiadamia tylko wtedy, gdy trzeba działać**, ma właściciela i monitoring. Harmonogram w chmurze (CI cron, zadania w chmurze, Managed Agents), a nie na laptopie.

**Pułapka:** powiadomienie przy każdym przebiegu, duplikaty PR po ponowieniu.

---

### Typowe pułapki

- Dwie sesje edytujące ten sam katalog roboczy.
- Agent, który „zalicza” testy przez ich osłabienie.
- Klucz API wpisany w plik workflow YAML.
- Workflow z uprawnieniami `write-all` „żeby działało”.
- Agent, który merguje własne PR-y.
- Jedna sesja ciągnięta przez dni z coraz większym, zaśmieconym kontekstem.
- Każdy zespół dodaje własne skille i komendy bez przeglądu i właściciela.
- Zaplanowane zadanie, które wysyła powiadomienie przy każdym przebiegu, także gdy nic się nie stało.
