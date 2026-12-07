## 🎯 Moduł 7 — najważniejsze tematy na egzamin

**Domena egzaminu:** Agent Fleet Operations for Software Delivery. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Pętla informacji zwrotnej.** Najczęstsza poprawna odpowiedź na pytanie „agent oddaje kod, który nie działa”: daj mu testy, typy, build lub zrzuty ekranu do samodzielnej weryfikacji (CLAUDE.md, reguły allow, hook `Stop`). Pilnuj, żeby nie osłabiał testów.
2. **Równoległość.** Osobne worktree lub gałęzie dla sesji równoległych. Subagenci do zadań pobocznych w jednej sesji. Ograniczeniem jest przepustowość review.
3. **Headless i harmonogram.** `claude -p`, `--output-format json`, `--allowedTools`, `--max-turns`, `--permission-mode`. Wynik jako PR lub raport, sandbox, krótkotrwałe poświadczenia, właściciel i monitoring.
4. **GitHub Actions.** `@claude`, `anthropics/claude-code-action`, klucz w secrets, minimalne `permissions` tokena, wyzwalanie na istotne zdarzenia, limity tur.
5. **Governance customizacji.** Warstwy ustawień (managed > … > user), deny wygrywa, customizacje projektu w repozytorium z review (CODEOWNERS), zatwierdzone marketplace'y, unikanie rozrostu.

### Wysokie prawdopodobieństwo

6. **AI w review PR:** znaleziska o wysokiej pewności z liniami, wytyczne review, niezależna sesja, człowiek decyduje o merge, agent nie zatwierdza własnego PR.
7. **Sterowanie długimi sesjami:** Esc, `/rewind`, plan mode, `/clear` i `/compact`, `/context`, trwała wiedza w CLAUDE.md.
8. **Dobór zadań cyklicznych:** idempotentne, z jasnym wynikiem i ograniczonym zakresem, powiadomienia tylko wtedy, gdy trzeba działać.

### Typowe pułapki

- Dwie sesje edytujące ten sam katalog roboczy.
- Klucz API wpisany w plik workflow YAML.
- Workflow z uprawnieniami `write-all` „żeby działało”.
- Agent, który merguje własne PR-y.
- Jedna sesja ciągnięta przez dni z coraz większym, zaśmieconym kontekstem.
- Każdy zespół dodaje własne skille i komendy bez przeglądu i właściciela.
- Zaplanowane zadanie, które wysyła powiadomienie przy każdym przebiegu, także gdy nic się nie stało.
