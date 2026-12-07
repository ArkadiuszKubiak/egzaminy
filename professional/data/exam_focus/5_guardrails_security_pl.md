## 🎯 Moduł 5 — najważniejsze tematy na egzamin

**Domena egzaminu:** Runtime Guardrails and Production Security. Oficjalna waga nie jest znana. Kurs jest długi (79 min), więc należy spodziewać się sporej liczby pytań. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Hook a instrukcja.** Jeśli reguła *musi* być egzekwowana (zakaz zapisu do `.env`, blokada `git push` na `main`), właściwą odpowiedzią jest hook `PreToolUse` (kod wyjścia 2 albo `permissionDecision: deny`) lub reguła deny. Nie wystarczy wpis w CLAUDE.md.
2. **Wybór zdarzenia hooka:**
   - formatowanie po edycji → `PostToolUse`,
   - blokada lub zatwierdzenie przed akcją → `PreToolUse`,
   - walidacja promptu → `UserPromptSubmit`,
   - „nie kończ, dopóki testy nie przejdą” → `Stop`.
3. **Tryby i reguły uprawnień.** `plan` = tylko odczyt, `acceptEdits` = edycje bez pytań, `bypassPermissions` = wyłącznie w izolacji. Deny > ask > allow. Managed settings są nadrzędne i mogą wyłączyć bypass.
4. **Prompt injection przez MCP, connectory i wspólne kanały.** Wyniki narzędzi i treści z connectorów to niezaufane dane. Obrona: najmniejsze uprawnienia, `ask` dla zapisu, allowlista serwerów, hooki.
5. **Przebiegi bez nadzoru.** Sandbox lub kontener, ograniczone narzędzia, limity, krótkotrwałe poświadczenia, weryfikacja testami i review PR, ślad audytowy.

### Wysokie prawdopodobieństwo

6. **Connectory:** dziedziczą uprawnienia użytkownika, admin kontroluje dostępność, zakresy read-only, potwierdzenia przy zapisie.
7. **Multiplayer i Claude Tag:** wspólna widoczność odpowiedzi, wielu nadawców instrukcji, własna tożsamość agenta o najmniejszych uprawnieniach, zakres kanałów, audyt.
8. **Bezpieczeństwo samych hooków i pluginów:** działają z uprawnieniami użytkownika, więc trzeba je przejrzeć. Admin może dopuścić tylko hooki zarządzane.

### Typowe pułapki

- „Dopisz do CLAUDE.md, żeby nigdy nie usuwał plików” jako jedyna kontrola.
- `bypassPermissions` na laptopie z dostępem do produkcji.
- Token MCP z pełnymi uprawnieniami administratora „dla wygody”.
- Agent w kanale Slack z poświadczeniami CTO.
- Uznanie podsumowania agenta za dowód, że testy przeszły.
- Reguła allow nadpisująca deny (w rzeczywistości deny zawsze wygrywa).
