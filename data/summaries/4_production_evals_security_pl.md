## Moduł 4: Production Engineering, Evals & Security — streszczenie z wyjaśnieniami

Cel modułu: udowodnić, że agent działający na etapie developmentu wytrzyma prawdziwy ruch produkcyjny — mierzalna jakość, przewidywalny koszt i opóźnienie, łagodne awarie i bezpieczeństwo.

### 4.2 Evals & Judges — ewaluacje i sędziowie

- **Najpierw kryteria sukcesu:** konkretne, mierzalne, osiągalne, istotne (np. „≥95% poprawnych kategorii na zbiorze z etykietami”, „p90 opóźnienia < 3 s”).
  *Dlaczego:* bez kryteriów nie da się stwierdzić, czy zmiana pomogła.
- **Zbiór ewaluacyjny:** reprezentatywne prawdziwe wejścia + przypadki brzegowe + przypadki adwersarialne; osobny **zbiór testowy (held-out)**, żeby nie „przeuczyć” promptu na znanych przykładach.
- **Metody oceny, w kolejności preferencji:**
  1. **Kodowa** — dokładne dopasowanie, regex, walidacja schematu JSON, testy jednostkowe. Szybka, tania, deterministyczna.
  2. **LLM-as-judge** — ocena otwartych odpowiedzi według **rubryki**; poproś o uzasadnienie przed oceną, **skalibruj z ocenami ludzi**, uważaj na bias pozycji i długości.
  3. **Ludzka** — złoty standard, wolna i droga; używaj do kalibracji pozostałych.
- **Uruchamiaj ewaluacje przy każdej zmianie** promptu/modelu (testy regresji). Więcej przypadków z automatyczną oceną > kilka sprawdzonych ręcznie.

### 4.3 Testing & Tracing — testy i śledzenie

- Testy jednostkowe kodu deterministycznego (parsery, obsługa narzędzi); w testach jednostkowych mockuj API, zachowanie modelu sprawdzaj ewaluacjami.
- **Tracing każdego kroku:** wejścia, wyjścia, wywołania narzędzi, `stop_reason`, zużycie tokenów, opóźnienie, `request-id`. SDK integrują się z OpenTelemetry.
- Loguj `usage` (wejście, wyjście, odczyt/zapis cache) — monitoring kosztu i trafień cache.

### 4.4 Failure Handling & Model Selection

- **Błędy:** 429 (respektuj `retry-after`), 529/5xx (ponów z wykładniczym backoffem + jitter), 400 (popraw, nie ponawiaj), 401/403 (konfiguracja/uprawnienia).
- **`stop_reason`:** `max_tokens` (zwiększ lub kontynuuj), `refusal` (model zapasowy lub łagodny komunikat), `pause_turn` (wznów).
- Streamuj długie zapytania, ustaw rozsądne timeouty.
- **Waliduj wyjście** (structured outputs, schematy) i miej ścieżki awaryjne: ponowienie, inny model, eskalacja do człowieka.
- **Wybór modelu:** najmocniejszy na start → jakość na ewaluacji → test tańszych modeli/niższego effort; patrz na opóźnienie, koszt ukończonego zadania, potrzeby kontekstu. Server-side fallbacks dla odmów.

### 4.5 Cost & Orchestration — koszt i orkiestracja

- **Najpierw darmowe wygrane:** prompt caching (stały prefiks, `cache_control`, odczyt ~0,1× ceny), przycięcie zbędnego kontekstu, właściwy `max_tokens`, Batches API dla pracy niepilnej (~50% taniej).
- **Potem kompromisy:** niższy `effort`, tańszy model do podzadań (Haiku/Sonnet jako workerzy, Opus jako orkiestrator), routing według trudności.
- **Wzorce:** prompt chaining, routing, parallelization (sekcje/głosowanie), orchestrator-workers, evaluator-optimizer. Równolegli sub-agenci skracają czas, ale mnożą tokeny.
- **Limity** są per organizacja/model (RPM, ITPM, OTPM); tokeny z cache mogą nie wliczać się do limitu ITPM.

### 4.6 Security — bezpieczeństwo

- **Prompt injection:** niezaufane treści (strony, maile, dokumenty, wyniki narzędzi) mogą zawierać instrukcje. Obrona: oddzielanie danych od instrukcji (tagi XML), traktowanie wyników narzędzi jako danych, najmniejsze uprawnienia narzędzi, potwierdzenie człowieka dla istotnych akcji, filtrowanie wyjścia, sandboxing.
  *Kluczowe:* nie da się tego rozwiązać samym promptem — potrzebna jest obrona warstwowa.
- **Sekrety:** klucze w zmiennych środowiskowych / sejfach, nigdy w kodzie ani w promptach; rotacja; osobne klucze per środowisko; workspace'y i limity wydatków.
- **Ochrona danych:** minimalizuj PII, redaguj; ustawienia retencji (ZDR, gdzie dostępne); izolacja tenantów w pamięci/RAG.
- **Sandboxing agentów:** ograniczony system plików i sieć, reguły uprawnień, hooki blokujące niebezpieczne komendy, brak `bypassPermissions` poza izolowanym kontenerem.
- **Obsługa wyjścia:** nigdy nie wykonuj wygenerowanego kodu/SQL/komend bez walidacji; escapuj wyjście renderowane w HTML.
- **Jailbreaki / nadużycia:** moderacja wejścia (np. Haiku jako szybki filtr), jasne zasady w prompcie systemowym, monitoring.

### 4.7 Cumulative Task — zadanie zbiorcze

Prototyp → metryki sukcesu → zbiór ewaluacyjny i gradery → tracing i logowanie kosztu → ponowienia, fallbacki, obsługa `stop_reason` → caching i routing modeli → threat modeling i utwardzenie → ponowne ewaluacje i porównanie z baseline przed wdrożeniem.

### Najważniejsze do zapamiętania

1. Kryteria sukcesu przed budową; mierzalne i konkretne.
2. Ocena: kod > LLM-judge z rubryką (skalibrowany) > człowiek (do kalibracji).
3. Ewaluacje przy każdej zmianie promptu/modelu; zbiór held-out.
4. Ponawiaj 429/5xx z backoffem; 400 popraw; zawsze obsługuj `stop_reason`.
5. Koszt: najpierw caching, przycinanie kontekstu, Batches; potem effort i tańsze modele.
6. Prompt injection: obrona warstwowa, dane ≠ instrukcje, najmniejsze uprawnienia, człowiek przy ważnych akcjach.
7. Sekrety poza kodem i promptami; osobne klucze per środowisko.
8. Nie wykonuj wyjścia modelu bez walidacji.
