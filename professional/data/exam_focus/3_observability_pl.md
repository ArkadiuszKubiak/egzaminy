## 🎯 Moduł 3 — najważniejsze tematy na egzamin

**Domena egzaminu:** Observability and Production Monitoring. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Co logować.** `usage` (z polami cache), `stop_reason`, `request-id`, model, opóźnienie, klasa błędu, wersja promptu, modelu i agenta. Pytanie typowo dotyczy brakującego pola, przez które nie da się zdiagnozować problemu.
2. **Właściwa metryka do scenariusza:**
   - koszt „skoczył” → koszt na ukończone zadanie, trafienia cache, tokeny wyjścia, liczba tur,
   - „ucięte odpowiedzi” → odsetek `max_tokens`,
   - „puste odpowiedzi” → odsetek odmów.
3. **Regresja po wdrożeniu.** Etykiety wersji na metrykach, oznaczone wdrożenia, porównanie z baseline'em, segmentacja (średnia ukrywa problem w jednym segmencie).
4. **Anomalie kosztowe i limity.** Workspace'y i klucze do przypisania kosztów, spend limits, alerty względem baseline'u, budżety sesji agentów, kwoty per tenant.

### Wysokie prawdopodobieństwo

5. **Dryf:** wejść, danych, zachowania. Monitorowanie rozkładów i odświeżanie ewaluacji próbkami z produkcji.
6. **Zamknięta pętla:** każda metryka ma właściciela, próg i działanie, a błędy z produkcji stają się przypadkami ewaluacyjnymi.
7. **Telemetria Claude Code:** OpenTelemetry przez zmienne środowiskowe (zwykle managed settings), metryki kosztu i tokenów, zmienione linie, PR-y, decyzje o narzędziach. Prompty nie są logowane domyślnie.
8. **Tracing agentów:** span per wywołanie modelu i narzędzia. Pozwala wskazać krok, który zawiódł.

### Typowe pułapki

- Dashboard bez alertów i właściciela.
- Koszt na zapytanie zamiast na ukończone zadanie.
- Wnioskowanie z jednej średniej bez segmentacji.
- Logowanie pełnych promptów z PII „na wszelki wypadek”.
- Brak oznaczenia wersji, przez co nie wiadomo, która zmiana spowodowała regresję.
