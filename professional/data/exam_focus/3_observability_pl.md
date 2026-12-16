## 🎯 Moduł 3 — najważniejsze tematy na egzamin

**Domena egzaminu:** Observability and Production Monitoring. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Co logować przy każdym wywołaniu

**Scenariusz:** klient zgłasza, że wczoraj o 14:00 dostał uciętą odpowiedź. Zespół nie potrafi ustalić, co się stało, bo loguje tylko treść odpowiedzi.

**Poprawna odpowiedź:** ustrukturyzowany rekord per wywołanie:

```json
{
  "request_id": "req_...",
  "model": "claude-opus-5-5",
  "prompt_version": "support-v14",
  "stop_reason": "max_tokens",
  "usage": {"input_tokens": 5120, "output_tokens": 4096,
            "cache_read_input_tokens": 4800, "cache_creation_input_tokens": 0},
  "latency_ms": 18200,
  "error_class": null,
  "tenant": "acme"
}
```

- **`request-id`** pozwala znaleźć konkretne żądanie (także w kontakcie z supportem Anthropic).
- **`stop_reason`** od razu mówi, że odpowiedź została ucięta (`max_tokens`), odmówiona (`refusal`) albo zakończona normalnie.
- **`usage` z polami cache** pokazuje koszt i skuteczność cache.
- **Wersje** (prompt, model, agent) pozwalają powiązać problem ze zmianą.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Logujmy pełne prompty i odpowiedzi wszystkich użytkowników”**: ryzyko PII i kosztu, a bez metadanych dalej nic nie wiesz.
- **„Wystarczy monitoring HTTP 5xx”**: ucięte odpowiedzi i odmowy to HTTP 200.

**Jak rozpoznać:** „nie da się zdiagnozować”, „nie wiemy, która wersja” → brakuje pola w logu. Pytanie często dotyczy właśnie **brakującego pola**.

---

#### 2. Właściwa metryka do objawu

**Scenariusz:** różne zespoły zgłaszają różne problemy. Który wskaźnik pokaże przyczynę?

| Objaw | Metryka |
|---|---|
| „Koszt skoczył” | koszt na **ukończone zadanie**, odsetek trafień cache, tokeny wyjściowe, liczba tur |
| „Odpowiedzi są ucięte” | odsetek `stop_reason = max_tokens` |
| „Puste / odmowne odpowiedzi” | odsetek `refusal` |
| „Wolno” | p50/p95 opóźnienia, czas do pierwszego tokenu, liczba tur |
| „Agent nie kończy zadań” | wskaźnik ukończenia, tury na zadanie, błędy narzędzi |

**Dlaczego błędne odpowiedzi są błędne:**
- **„Koszt na zapytanie”**: tańsze zapytania mogą oznaczać więcej zapytań na zadanie.
- **„Średnie opóźnienie”**: ukrywa ogon (p95), który czują użytkownicy.

**Jak rozpoznać:** dopasuj metrykę do objawu. Odpowiedź z metryką „ogólną” zamiast konkretnej zwykle jest błędna.

---

#### 3. Regresja po wdrożeniu

**Scenariusz:** po wtorkowym wdrożeniu skuteczność agenta spadła z 91% do 84%, ale tylko dla klientów z Niemiec.

**Poprawna odpowiedź:**
- **etykiety wersji** (prompt, model, agent) na każdej metryce,
- **oznaczenia wdrożeń** na wykresach,
- **porównanie z baseline'em** sprzed zmiany,
- **segmentacja** (język, klient, typ zadania): średnia globalna może wyglądać dobrze, a jeden segment się załamał.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Spójrzmy na globalną średnią”**: problem w jednym segmencie się rozmywa.
- **„Wróćmy do poprzedniego modelu na ślepo”**: bez etykiet wersji nie wiadomo, która zmiana jest winna (może to prompt).

**Jak rozpoznać:** „po wdrożeniu”, „tylko dla części użytkowników” → wersje, oznaczenia wdrożeń, segmentacja.

---

#### 4. Anomalie kosztowe i limity wydatków

**Scenariusz:** jeden z agentów wpadł w pętlę w weekend i wydał budżet miesięczny w dwa dni. Nikt nie dostał alarmu.

**Poprawna odpowiedź:**
- **workspace'y i osobne klucze** per zespół lub produkt, żeby przypisać koszt,
- **spend limits** na workspace (twardy sufit),
- **alerty względem baseline'u** (np. „koszt godzinowy > 3× normy”),
- **budżety sesji agentów** i limity tur/czasu,
- **kwoty per tenant** w aplikacji wielu klientów.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Przegląd faktury na koniec miesiąca”**: za późno.
- **„Poproś agenta w prompcie, żeby nie przekraczał budżetu”**: prośba, a nie limit.

**Jak rozpoznać:** „wydał za dużo”, „nikt nie zauważył” → limity + alerty + przypisanie kosztów.

---

### Wysokie prawdopodobieństwo

#### 5. Dryf

**Scenariusz:** po pół roku agent obsługi klienta działa gorzej, choć nikt nic nie zmieniał.

**Poprawna odpowiedź:** dryf wejść (nowe typy pytań, nowy produkt), danych (nieaktualna baza wiedzy) albo zachowania. Monitoruj rozkłady (tematy, długości, odsetek eskalacji) i odświeżaj zbiór ewaluacyjny próbkami z produkcji.

**Pułapka:** zakładanie, że stały prompt = stała jakość.

#### 6. Zamknięta pętla

**Scenariusz:** jest dashboard z 40 wykresami, ale nikt na niego nie patrzy.

**Poprawna odpowiedź:** każda metryka ma **właściciela, próg i działanie**. Błędy z produkcji stają się **przypadkami ewaluacyjnymi**, żeby nie wróciły.

**Pułapka:** dashboard bez alertów i bez właściciela.

#### 7. Telemetria Claude Code

**Scenariusz:** firma chce wiedzieć, ile kosztuje Claude Code per zespół i jak jest używany.

**Poprawna odpowiedź:** OpenTelemetry ustawione centralnie przez **managed settings**:

```json
{"env": {
  "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
  "OTEL_METRICS_EXPORTER": "otlp",
  "OTEL_EXPORTER_OTLP_ENDPOINT": "https://otel.company.internal"
}}
```

Dostępne są metryki kosztu, tokenów, sesji, zmienionych linii, PR-ów i commitów oraz zdarzenia decyzji o narzędziach. **Treść promptów nie jest logowana domyślnie** (trzeba to jawnie włączyć).

**Pułapka:** prośba do programistów, żeby sami ustawili zmienne. Część tego nie zrobi.

#### 8. Tracing agentów

**Scenariusz:** agent wieloetapowy czasem daje zły wynik i nie wiadomo, na którym kroku.

**Poprawna odpowiedź:** trace z **spanem per wywołanie modelu i narzędzia** (wejście, wyjście, czas, błąd, wersja). Pozwala wskazać pierwszy krok, który zawiódł.

**Pułapka:** logowanie tylko wyniku końcowego.

---

### Typowe pułapki

- Dashboard bez alertów i właściciela.
- Koszt na zapytanie zamiast na ukończone zadanie.
- Wnioskowanie z jednej średniej bez segmentacji.
- Monitoring tylko błędów HTTP, gdy ucięcia i odmowy to HTTP 200.
- Logowanie pełnych promptów z PII „na wszelki wypadek”.
- Brak oznaczenia wersji, przez co nie wiadomo, która zmiana spowodowała regresję.
