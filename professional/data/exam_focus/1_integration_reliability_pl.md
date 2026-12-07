## 🎯 Moduł 1 — najważniejsze tematy na egzamin

**Domena egzaminu:** Production Integration, Reliability, and Knowledge Grounding. Oficjalna waga nie jest znana (zob. sekcję o egzaminie poniżej). Prawdopodobieństwa to szacunek na podstawie opisu domeny i lekcji kursu.

### Bardzo wysokie prawdopodobieństwo

1. **Zaufane źródła w web search.** Scenariusz typu „asystent ma odpowiadać tylko na podstawie dokumentacji producenta i strony regulatora”. Poprawna odpowiedź to `allowed_domains` z listą serwisów, cytaty w odpowiedzi i `max_uses` dla kosztu. Błędne odpowiedzi:
   - prośba w prompcie,
   - `blocked_domains` z „podejrzanymi” stronami (lista nigdy nie jest kompletna),
   - jednoczesne użycie `allowed_domains` i `blocked_domains`.
2. **Bramka ewaluacyjna w CI/CD.** Zmiana promptu, modelu lub schematu narzędzia uruchamia ewaluacje. Spadek poniżej baseline'u blokuje wdrożenie. Prompty i konfiguracje są wersjonowane jak kod.
3. **Bezpieczna migracja modelu.** Przypięte ID, release notes i breaking changes, `count_tokens` przy zmianie tokenizera, ponowne strojenie `effort`, pełne ewaluacje, potem shadow → canary → rollout. Stare ID zostaje gotowe do rollbacku.
4. **Ponowienia i idempotencja.** 429 z `retry-after`, 5xx/529 z backoffem i jitterem, 400 bez ponowień. Jedna warstwa ponowień (SDK już ponawia). Narzędzia z efektami ubocznymi muszą być idempotentne.

### Wysokie prawdopodobieństwo

5. **Obsługa wyniku, który nie jest wyjątkiem:** `refusal` (HTTP 200, `stop_details`, server-side `fallbacks`), błędy web search jako obiekt w `content`, `pause_turn` przy narzędziach serwerowych.
6. **Diagnoza RAG:** zła odpowiedź? Najpierw sprawdź, czy właściwy fragment w ogóle został wyszukany (recall@k), dopiero potem prompt i model. Wyszukiwanie hybrydowe, reranking, metadane wersji.
7. **Batches dla wolumenu:** ~50% taniej, wyniki w dowolnej kolejności, klucz `custom_id`, pojedyncza obsługa `errored` i `expired`.
8. **Sekrety i środowiska w CI:** osobne klucze i workspace'y per środowisko, sejf sekretów, krótkotrwałe poświadczenia (WIF).

### Typowe pułapki

- „Przejdźmy na nowy model od razu dla 100% ruchu, bo jest mocniejszy”. Brak ewaluacji, shadow i canary.
- Ponowienia na każdej warstwie (aplikacja + kolejka + gateway + SDK) mnożą liczbę prób i pogłębiają awarię.
- Ponawianie 400 „aż przejdzie”.
- Szukanie przyczyny złych odpowiedzi RAG w temperaturze lub w modelu, zanim zmierzy się wyszukiwanie.
- Citations razem z `output_config.format` zwracają 400.
