## Moduł 3: Observability & Production Monitoring — streszczenie z wyjaśnieniami

Cel modułu: oprzyrządować systemy z Claude i monitorować regresje, dryf oraz anomalie kosztowe.

### 3.1 Widoczność — co można zmierzyć

- **Z każdej odpowiedzi API:**
  - `usage`: `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, a także użycie narzędzi serwerowych,
  - `stop_reason` (`end_turn`, `max_tokens`, `tool_use`, `pause_turn`, `refusal`) oraz `stop_details` przy odmowie,
  - `request-id` do korelacji ze wsparciem Anthropic,
  - przy fallbackach model, który faktycznie obsłużył zapytanie (`response.model`, `usage.iterations`).
- **Metryki pochodne:**
  - opóźnienie (TTFT i całkowite, p50/p95/p99),
  - koszt na zapytanie i **na ukończone zadanie**,
  - współczynnik trafień cache,
  - błędy według klasy (429, 5xx/529, 400),
  - odsetek odmów i ucięć (`max_tokens`),
  - liczba wywołań i błędów narzędzi na przebieg, liczba tur i ponowień.
- **Sygnały jakości:** ewaluacje online na próbce ruchu (kod, sędzia LLM z rubryką), feedback użytkowników (oceny, poprawki, eskalacje) i sukces zadania (zgłoszenie rozwiązane, PR zmergowany).
- **Tracing agentów:** jeden trace na zadanie, spany dla wywołań modelu i narzędzi (wejście, wyjście, czas, tokeny, `stop_reason`). SDK integrują się z OpenTelemetry, a sesje Managed Agents podgląda się w Console.
  *Dlaczego:* „agent się pomylił” zamienia się w „krok 7 dostał pusty wynik narzędzia”.
- **Telemetria Claude Code:** OpenTelemetry (`CLAUDE_CODE_ENABLE_TELEMETRY=1` + zmienne `OTEL_*`, zwykle przez managed settings). Daje sesje, tokeny i koszt, zmienione linie, commity i PR-y, aktywny czas, decyzje o narzędziach. Treść promptów nie jest domyślnie logowana (opt-in).
- **Prywatność logów:** redaguj PII i sekrety, ograniczaj dostęp, ustaw retencję.

### 3.2 Zamykanie pętli na metrykach

- **Metryka musi prowadzić do decyzji:** właściciel, próg, alert i działanie (rollback, analiza, strojenie). Dashboard, na który nikt nie reaguje, to nie observability.
- **Baseline i segmentacja:** porównuj z poprzednią wersją lub poprzednim tygodniem. Dziel dane według trasy, klienta, wersji promptu, modelu i języka.
  *Pułapka:* średnia ukrywa regresję w jednym segmencie.
- **Wykrywanie regresji:** alerty na wynik ewaluacji, odmowy, ucięcia, błędy narzędzi, percentyle opóźnień i koszt zadania, szczególnie po wdrożeniach (oznaczaj wdrożenia na dashboardach). Każda metryka niesie etykietę wersji (hash promptu, ID modelu, wersja agenta).
- **Dryf:**
  - wejść (nowe typy pytań, języki, dłuższe dokumenty),
  - danych (zmieniona baza wiedzy),
  - zachowania (po zmianie modelu lub promptu).
  Wykrywasz go przez monitoring rozkładów, etykietowanie próbek i odświeżanie zbioru ewaluacyjnego.
- **Feedback do ewaluacji:** każdy istotny błąd z produkcji staje się przypadkiem testowym, który blokuje przyszłe wydania.
- **Wskaźniki wyprzedzające** (błędy narzędzi, ponowienia, ucięcia, spadek trafień cache) ostrzegają wcześniej niż **opóźnione** (skargi, churn, faktura).

### 3.3 Zarządzanie wydatkami

- **Przypisanie kosztów:** osobne workspace'y i klucze per zespół, produkt i środowisko, do tego tagi funkcji we własnych logach. Usage and Cost Analytics API raportuje koszt według workspace'u, klucza i modelu.
- **Limity:**
  - spend limits workspace'ów i rate limits ograniczają skutki błędu lub nadużycia,
  - budżet sesji Managed Agents ogranicza pojedynczą sesję,
  - kwoty per użytkownik lub tenant w aplikacji.
- **Anomalie:** alertuj na koszt zadania, użytkownika lub godziny względem baseline'u, nagły spadek trafień cache oraz skok tokenów wyjścia lub liczby tur (pętla agenta).
- **Główne czynniki kosztu:** mix modeli, `effort`, tokeny wyjścia i thinking, rozmiar kontekstu na turę, trafienia cache, liczba tur i subagentów, ponowienia, liczba wyszukiwań.
- **Claude Code:** `/cost` pokazuje koszt sesji. Admini mają analitykę użycia, spend limits i managed settings (np. domyślny model).
- **Ekonomia jednostkowa:** koszt ukończonego zadania lub wyniku biznesowego, a nie koszt zapytania.
  *Pułapka:* tańsze zapytanie, które wymaga ponowień albo poprawek człowieka, wcale nie jest tańsze.

### Najważniejsze do zapamiętania

1. Loguj `usage`, `stop_reason`, `request-id`, model, opóźnienia, błędy i wersję (prompt, model, agent).
2. Kluczowe metryki: koszt na ukończone zadanie, trafienia cache, odmowy, ucięcia, błędy narzędzi, p95.
3. Tracing per zadanie ze spanami modelu i narzędzi (OpenTelemetry).
4. Metryka bez progu, alertu, właściciela i działania jest bezużyteczna.
5. Segmentuj i porównuj z baseline'em. Oznaczaj wdrożenia.
6. Błędy z produkcji wracają jako przypadki ewaluacyjne.
7. Wydatki: workspace'y i klucze do przypisania, spend limits, alerty anomalii, budżety sesji.
