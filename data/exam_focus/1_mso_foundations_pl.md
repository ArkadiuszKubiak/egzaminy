## 🎯 Moduł 1 — najważniejsze tematy na egzamin

**Powiązane domeny:** Model Selection and Optimization (16,8%: LLM Fundamentals 5,2%, Technical Fundamentals 6,1%, Model Selection 2,7%, Cost and Token 2,8%) · Claude API Mechanics (6,8%) · Output Handling (2,6%) · Debugging and Error Handling (2,6%).

Moduł 1 obejmuje łącznie ok. **25–30% egzaminu**.

### Bardzo wysokie prawdopodobieństwo

1. **Batch API kontra zapytania w czasie rzeczywistym.** To był temat **oficjalnego przykładowego pytania**. Gdy praca jest niepilna i masowa, a liczy się koszt, wybierz Message Batches API (ok. 50% taniej, wyniki do 24 h). Gdy potrzebny jest interaktywny czat, wybierz zwykłe zapytania ze streamingiem.
2. **Wybór modelu i kompromisy.** Opus, Sonnet i Haiku różnią się jakością, opóźnieniem i kosztem. Zaczyna się od mocnego modelu i ewaluacji, potem testuje tańsze opcje. Liczy się koszt ukończonego zadania.
3. **Tokeny i okno kontekstu.** Wszystko liczone jest w tokenach. Wejście, narzędzia, historia, wyjście i myślenie dzielą jedno okno. API jest bezstanowe.
4. **Thinking i effort.** `thinking: {type: "adaptive"}` oraz `output_config.effort`. Zmiany łamiące między wersjami modeli: `budget_tokens`, `temperature`/`top_p`/`top_k` i prefill są usunięte.
5. **Obsługa `stop_reason`.** `max_tokens` oznacza ucięcie, `refusal` odmowę, `tool_use` prośbę o narzędzie. Zawsze sprawdzaj go, zanim odczytasz treść.
6. **Błędy i ponowienia.** 400 trzeba poprawić, nie ponawiać. 429 ponawiasz z backoffem i `retry-after`. 5xx/529 ponawiasz z backoffem. SDK domyślnie robi 2 ponowienia.

### Wysokie prawdopodobieństwo

7. **Prompt caching.** Działa na dopasowaniu prefiksu w kolejności tools → system → messages. Ma `cache_control`, TTL 5 min (lub 1 h), maks. 4 punkty, minimalną długość i pola `usage` dla cache.
8. **Structured outputs.** `output_config.format` lub `messages.parse()` zamiast proszenia o JSON. Dochodzi do tego defensywne parsowanie i sceptycyzm wobec pewnie brzmiących odpowiedzi.
9. **Streaming.** Służy do długich odpowiedzi (unika timeoutów) i do UI (krótszy czas do pierwszego tokena). Zdarzenia SSE, helper `get_final_message()`.
10. **Techniki promptowania.** Zero-shot, single-shot, multi-shot (few-shot).
11. **SDK a REST.** Nagłówki `x-api-key` i `anthropic-version`, klient async, platformy zewnętrzne (Bedrock, Vertex, Foundry) z dedykowanymi klientami.

### Typowe pułapki

- Mylenie `max_tokens` (limit wyjścia, obejmuje myślenie) z oknem kontekstu (`max_input_tokens`).
- „Ustaw temperature=0 dla determinizmu”. Na obecnych modelach ten parametr jest usunięty.
- `display: "omitted"` nie obniża kosztu myślenia. Koszt obniża niższy `effort`.
- Wyniki batcha łączy się po `custom_id`, nie po kolejności.
