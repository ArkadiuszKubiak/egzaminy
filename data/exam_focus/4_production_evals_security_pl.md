## 🎯 Moduł 4 — najważniejsze tematy na egzamin

**Powiązane domeny:** Security and Safety (8,1%: AI Application Security 3,2%, Guardrails 2,3%, Hooks 1,0%, Identity/Secrets 1,6%) · Eval, Testing and Debugging (2,6%) · Cost and Token Management (2,8%) · Output Handling (2,6%) · Model Selection and Tradeoffs (2,7%).

Moduł 4 obejmuje łącznie ok. **15–20% egzaminu**.

### Bardzo wysokie prawdopodobieństwo

1. **Prompt injection.** To był temat **oficjalnego przykładowego pytania**: ukryte instrukcje na stronie podsumowywanej przez agenta. Prawidłowa obrona:
   - treść z zewnątrz traktuje się jako **niezaufane dane**, oddzielone od zaufanych instrukcji,
   - stosuje się **najmniejsze uprawnienia i guardraile lub hooki**, żeby wstrzyknięty tekst nie mógł wywołać wrażliwych akcji.

   Błędne odpowiedzi w tym pytaniu to temperatura, „uprzejma prośba” w prompcie i większy model (który bywa nawet bardziej podatny).
2. **Warstwowe guardraile i secure-by-design.** Najmniejsze uprawnienia, IAM, prywatność, polityka treści. Reguły biznesowe egzekwuje się w kodzie narzędzi, nie w prompcie.
3. **Debugowanie i obsługa błędów.** Rozpoznaj typ błędu (400, 401/403, 429, 5xx/529, `refusal`, `max_tokens`) i dobierz strategię odzyskiwania. Z tracingu ustal, czy problem leży w warstwie integracji, czy w wyjściu modelu.
4. **Sekrety i klucze.** Zmienne środowiskowe lub menedżer sekretów, rotacja po wycieku, osobne klucze i workspace'y z limitami. Nigdy w prompcie ani w repozytorium.

### Wysokie prawdopodobieństwo

5. **Ewaluacje.** Kryteria sukcesu, zbiór reprezentatywny z przypadkami brzegowymi, held-out. Kolejność ocen: kod > sędzia LLM z rubryką (skalibrowany z ludźmi) > człowiek. Testy regresji przy każdej zmianie.
6. **Koszt i opóźnienie.** Najpierw darmowe wygrane: caching, przycinanie kontekstu, batch. Potem `effort`, tańsze modele i routing. Streaming skraca czas do pierwszego tokena, ale nie cały czas generowania.
7. **Odporność.** Backoff z jitterem, ograniczona liczba ponowień w jednej warstwie, idempotentne narzędzia, circuit breaker, model zapasowy.
8. **PII i wycieki danych.** Minimalizacja i redakcja danych, także w logach i trace'ach. Izolacja tenantów. Uwaga na eksfiltrację przez obrazy w Markdownie.
9. **Wyjście modelu jest niezaufane.** Escapowanie HTML, sandbox dla kodu, walidacja SQL i komend.

### Typowe pułapki

- „Dodaj do promptu prośbę, żeby użytkownicy nie wysyłali złośliwych instrukcji”. To nie jest mechanizm, którego da się wymusić.
- Zakładanie, że prompt systemowy pozostanie tajny.
- Zanieczyszczenie ewaluacji (przypadki testowe w prompcie jako przykłady).
- Różnica 2 punktów na 50 przypadkach mieści się w szumie statystycznym.
