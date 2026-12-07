## Moduł 8: Cost and Latency Optimization at Scale — streszczenie z wyjaśnieniami

Cel modułu: obniżać koszt i opóźnienie bez utraty jakości potrzebnej w zadaniu i udowadniać to pomiarem.

### 8.1 Wybór modelu

- **Klasy modeli:**
  - Haiku: szybki i najtańszy, do klasyfikacji, routingu, ekstrakcji i zadań subagentów,
  - Sonnet: balans jakości, szybkości i ceny,
  - Opus: długie zadania agentowe i trudna praca z wiedzą, domyślny punkt startu dla złożonych agentów,
  - Fable: najmocniejszy i najdroższy, sięgasz po niego, gdy ewaluacje na wyższym `effort` dalej nie wystarczają.
- **Przykładowe ceny** (za milion tokenów wejścia / wyjścia, przed cytowaniem sprawdź aktualny cennik): Haiku 5.5 $0.10 / $0.50 (prompt do 100K tokenów), Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20, Fable 5.2 $8 / $40. Tokeny wyjściowe są ok. 5× droższe od wejściowych.
- **Wybieraj na podstawie ewaluacji.** Zacznij od mocnego modelu, zbuduj ewaluację, potem testuj tańsze modele lub niższy `effort` i zostaw najtańszą konfigurację, która przechodzi. *Dlaczego:* liczy się **koszt udanego zadania**, a nie cena tokena. Tańszy model, który potrzebuje więcej prób i tur, może kosztować więcej.
- **Mieszaj modele:** mały model klasyfikuje i obsługuje łatwe przypadki, duży trudne. Orkiestrator na mocnym modelu, subagenci na tańszych. Eskalacja przy niskiej pewności.

### 8.2 Poziom effort w Claude Code

- **`effort`** steruje tym, ile model myśli i jak bardzo jest dokładny (`low`, `medium`, `high`, `xhigh`, `max`). Wyższy = więcej tokenów i czasu, zwykle lepszy wynik w trudnych zadaniach. Niższy = szybciej i taniej w prostych.
- **W Claude Code:** `/effort` lub `/model`, ustawienia, albo per subagent lub skill. Niski przy szybkich edycjach i wyszukiwaniu, wysoki przy trudnym debugowaniu, architekturze i refaktoryzacji wielu plików.
- **W API:** parametr `effort`. Na nowych modelach to główna kontrola głębokości myślenia (np. Opus 5.5 ma domyślnie `medium` i nie da się wyłączyć myślenia, `effort` jest jedynym pokrętłem).
- *Zasada:* wybierz najniższy poziom, który przechodzi ewaluacje dla danego typu zadania, i podnoś go tylko tam, gdzie mierzalnie pomaga.

### 8.3 Czym jest thinking

- **Thinking** to rozumowanie modelu przed odpowiedzią. Na obecnych modelach jest **adaptacyjne** (`thinking: {type: "adaptive"}`): model sam decyduje, ile myśleć, a `effort` to ukierunkowuje. Stary stały `budget_tokens` jest przestarzały albo odrzucany.
- **Rozliczenie:** tokeny myślenia są płatne jak **tokeny wyjściowe**, także gdy wyświetlanie jest pominięte lub streszczone. *Pułapka:* `display: "omitted"` zmienia to, co widzisz, a nie to, ile płacisz.
- **Opóźnienie:** więcej myślenia to dłuższy czas do pierwszego widocznego tokenu odpowiedzi. Streaming i streszczone myślenie poprawiają odczuwalne opóźnienie.
- **W pętli z narzędziami** bloki myślenia odsyła się bez zmian razem z wynikami narzędzi.

### 8.4 Niższy koszt workflow z dużą liczbą narzędzi

- **Gdzie idą pieniądze:** każda tura wysyła cały kontekst: definicje narzędzi, historię i wszystkie poprzednie wyniki narzędzi. Duże wyniki i wiele tur mnożą tokeny wejściowe.
- **Dźwignie:**
  - **prompt caching** stałego prefiksu (narzędzia, system prompt, początek historii), prefiks bajt w bajt identyczny (bez znaczników czasu, stała kolejność narzędzi),
  - **tool search / odroczone ładowanie** (`defer_loading: true`), żeby setki definicji nie szły w każdej turze,
  - **przycinanie wyników narzędzi:** tylko potrzebne pola, paginacja, streszczenie,
  - **programmatic tool calling:** model pisze kod, który wywołuje narzędzia i filtruje wyniki w sandboxie, więc dane pośrednie nie trafiają do kontekstu,
  - **context editing / compaction:** czyszczenie starych wyników, streszczanie długiej historii,
  - **mniej tur:** lepszy projekt narzędzi (jedno, które załatwia sprawę, zamiast pięciu „gadatliwych”), równoległe wywołania,
  - **Batches API** (ok. 50% taniej) dla pracy, która nie wymaga natychmiastowej odpowiedzi.
- **Mierz** pola `usage` (input, output, cache read/write) per żądanie i per zadanie.

### 8.5 Równoległe wywołania narzędzi

- **Co to jest:** model zwraca kilka niezależnych bloków `tool_use` w jednej odpowiedzi. Twój kod wykonuje je **współbieżnie** i odsyła **wszystkie wyniki w jednej wiadomości user** (po jednym `tool_result` na `tool_use_id`).
- **Zysk:** mniej rund i tur, czyli niższe opóźnienie i mniej ponownego wysyłania kontekstu.
- *Pułapki:*
  - wykonywanie po kolei marnuje zysk,
  - wyniki w osobnych wiadomościach oduczają model równoległości,
  - zależnych wywołań (B potrzebuje wyniku A) nie da się zrównoleglić.
  `disable_parallel_tool_use` wyłącza równoległość, gdy wymagana jest ścisła kolejność.

### 8.6 Streaming wywołań narzędzi

- **Problem:** bez streamingu duże wejście narzędzia (plik, długi dokument) przychodzi dopiero po całym wygenerowaniu, a UI wygląda na zawieszony.
- **Streaming** wysyła zdarzenia w trakcie generowania: delty tekstu i fragmenty `input_json_delta`. **`eager_input_streaming: true`** na narzędziu wysyła wejście bez buforowania po stronie serwera.
- **Obowiązki klienta:**
  - pokazuj postęp wcześnie, ale **nie uruchamiaj** narzędzia przed kompletnym wejściem,
  - częściowy JSON parsuj tolerancyjnie tylko do wyświetlania, a końcowe wejście waliduj ze schematem,
  - sprawdzaj `stop_reason` (`max_tokens` znaczy, że wejście może być ucięte).
- *Pułapka:* streaming poprawia **odczuwalne** opóźnienie (czas do pierwszego tokenu, postęp), a nie liczbę tokenów ani koszt.

### Przekrojowo

- **Fast mode** (gdzie dostępny): szybsze generowanie tego samego modelu za wyższą cenę, czyli opóźnienie kupione za pieniądze.
- **Kolejność dźwigni opóźnienia według ryzyka:** ustawienia (caching, streaming, wyświetlanie myślenia) → zmiany pętli i wyjścia (równoległość, mniej tur, krótsze odpowiedzi) → kompromisy (niższy `effort`, mniejszy model, fast mode). Każdą zmianę sprawdza ewaluacja.
- **Metryki:** czas do pierwszego tokenu, czas całego zadania, koszt udanego zadania, odsetek trafień cache, tury na zadanie.

### Najważniejsze do zapamiętania

1. Model i `effort` dobierasz ewaluacją. Celem jest najniższy koszt **udanego** zadania.
2. Routing: tani model do łatwych przypadków, mocny do trudnych, eskalacja przy niskiej pewności.
3. Thinking jest adaptacyjne, sterowane przez `effort` i płatne jak tokeny wyjściowe, nawet gdy go nie widać.
4. Koszt narzędzi: caching prefiksu, tool search, przycinanie wyników, programmatic tool calling, compaction, Batches.
5. Równoległe wywołania: wykonuj współbieżnie, wszystkie wyniki w jednej wiadomości.
6. Streaming narzędzi: pokazuj postęp, ale uruchamiaj dopiero po kompletnym i zwalidowanym wejściu.
7. Fast mode i mniejsze modele to kompromisy. Najpierw darmowe dźwignie, potem płatne.
