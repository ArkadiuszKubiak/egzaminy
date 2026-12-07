## Moduł 2: Production-Grade Prompting, Agents & Tool Use — streszczenie z wyjaśnieniami

Moduł prowadzi od pierwszej integracji do niezawodnego agenta: jak pisać prompty, kiedy używać myślenia, jak projektować narzędzia, streamować, zarządzać kontekstem i pamięcią oraz przetwarzać obrazy, PDF-y i duże wolumeny.

### 2.1 Prompting Craft — rzemiosło promptowania

- **Jasno i bezpośrednio:** zadanie, odbiorca, kryteria sukcesu, format wyjścia. Wyobraź sobie, że briefujesz bystrego nowego współpracownika, który nic nie wie o projekcie.
- **Wyjaśniaj „dlaczego”:** model lepiej uogólnia zasadę, gdy zna jej powód (np. „bez wielokropków, bo tekst czyta syntezator mowy”).
- **Tagi XML** (`<document>`, `<instructions>`, `<example>`) oddzielają instrukcje od danych — mniej pomyłek i lepsza ochrona przed prompt injection.
- **Długie dokumenty na górze, pytanie na końcu.**
- **Przykłady (few-shot):** różnorodne i poprawne — mają bardzo silny wpływ na format.
- **Instrukcje pozytywne** („pisz akapitami”) zamiast samych zakazów.
- **Bez krzyku:** „CRITICAL! MUST!” pisane dla starszych modeli może powodować nadreakcję w nowych — warto usuwać takie „naleciałości”.
- **Prompt to kod:** wersjonuj i testuj zmiany na ewaluacji.

### 2.2 Extended Thinking — rozszerzone myślenie

- `thinking: {type: "adaptive"}` + `output_config.effort` — model sam dobiera ilość rozumowania.
- *Kiedy:* matematyka, wieloetapowe planowanie, trudny kod. Dla prostych zadań niski effort.
- Tokeny myślenia są płatne jak wyjście; treść domyślnie pominięta (`display: "summarized"` dla podsumowania).
- **W pętli narzędzi bloki myślenia odsyła się bez zmian** — nie edytuj ich ani nie usuwaj (preserved thinking, kontrola edycji historii).
- `budget_tokens` jest przestarzały/usunięty w nowych modelach.

### 2.3 Tool-Use and Schema Design — narzędzia i schematy

- **Narzędzie = `name` + `description` + `input_schema`.** Opis jest najważniejszy: co robi, kiedy używać, kiedy nie, znaczenie parametrów, co zwraca.
- **Przepływ:** `stop_reason: "tool_use"` → Twój kod wykonuje → wiadomość `user` z blokami `tool_result` (z pasującym `tool_use_id`) → powtarzaj do `end_turn`.
- **Równoległe wywołania:** wszystkie `tool_result` w **jednej** wiadomości użytkownika. Błąd narzędzia → `is_error: true` z czytelnym komunikatem, nie pomijaj wyniku.
- **`strict: true`** (z `additionalProperties: false` i `required`) gwarantuje poprawny względem schematu input.
- **`tool_choice`:** `auto` / `none`; wymuszone `any`/`tool` są odrzucane w najnowszych modelach — steruj promptem albo użyj structured outputs, jeśli chodzi tylko o JSON.
- **Projekt narzędzi:** mało, dobrze zakresowanych narzędzi; łącz nakładające się; czytelne nazwy; zwięzłe, istotne wyniki (paginacja, obcinanie z podpowiedzią) zamiast surowych zrzutów.
- Input narzędzia parsuj parserem JSON, nigdy porównaniem stringów.
- **Narzędzia serwerowe** (web search, web fetch, code execution) działają po stronie Anthropic; klienckie — w Twoim kodzie. **Tool Runner** w SDK automatyzuje pętlę.

### 2.4 Streaming Responses

- `client.messages.stream(...)` — zdarzenia SSE; do UI czatu i dużych `max_tokens`.
- Kolejność: `message_start` → `content_block_start` → `content_block_delta` (`text_delta`, `input_json_delta`, `thinking_delta`) → `content_block_stop` → `message_delta` (stop_reason, usage) → `message_stop`; mogą pojawić się `ping` i `error`.
- Używaj helperów SDK (`text_stream`, `get_final_message()`).
- Input narzędzi streamuje się jako częściowy JSON; przy `eager_input_streaming` sam walidujesz końcowy JSON.
- Obsłuż błędy w trakcie strumienia oraz zakończenia `max_tokens`/`refusal`.

### 2.5 Context Engineering — inżynieria kontekstu

- Cel: **najmniejszy zestaw tokenów o wysokim sygnale**, który maksymalizuje szansę na dobry wynik.
- **Just-in-time retrieval:** daj agentowi narzędzia do pobierania danych, zamiast ładować wszystko z góry.
- **Prompt caching:** stałe treści na początku + `cache_control`; odczyt z cache ok. 10% ceny wejścia; każda zmiana bajtu w prefiksie unieważnia cache za nią.
- **Długie sesje:** compaction (serwerowe streszczanie starszego kontekstu), context editing (czyszczenie starych wyników narzędzi), zewnętrzna pamięć.
- **Sub-agenci** z czystym kontekstem wykonują skupioną pracę i zwracają skrót.

### 2.6 Agent Construction — budowa agenta

- **Agent = model + narzędzia + pętla + środowisko.**
- Buduj agenta tylko gdy: zadanie otwarte, wartość uzasadnia koszt, model sobie poradzi, błędy są odwracalne. Inaczej: pojedyncze wywołanie lub workflow (chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer).
- **Niezbędne:** warunki stopu (limit iteracji / task budget), obsługa błędów narzędzi, logowanie/tracing, bramki zatwierdzenia przez człowieka dla ryzykownych akcji.
- **Opcje:** ręczna pętla, Tool Runner (SDK), Managed Agents (Anthropic hostuje pętlę i sandbox), Claude Agent SDK (harness Claude Code jako biblioteka).
- Daj agentowi sposób na **weryfikację własnej pracy** (testy, sprawdzenia).

### 2.7 Agent Memory — pamięć agenta

- Model nie pamięta między zapytaniami — pamięć się **projektuje**.
- Krótkotrwała = kontekst rozmowy; długotrwała = zewnętrzny magazyn czytany/zapisywany przez narzędzia (np. memory tool `memory_20250818` na Twoim storage).
- Ustrukturyzowane notatki (pliki postępu, listy zadań) przenoszą stan przez resety kontekstu/compaction.
- Zapisuj decyzje i fakty, nie surowe transkrypcje; separuj pamięć per użytkownik/tenant; treść pamięci to **dane, nie instrukcje**.

### 2.8 Cumulative Debug Task — typowe błędy produkcyjne

Brak `tool_result` dla `tool_use` (400) · wyniki narzędzi rozbite na kilka wiadomości · usunięte/edytowane bloki myślenia · ucięcie `max_tokens` wzięte za koniec · ignorowanie `stop_reason` · klucz w kodzie · brak ponowień 429/529 · cache unieważniany przez znacznik czasu w prompcie systemowym · JSON parsowany regexem zamiast structured outputs.

### 2.9 Multimodal and Batch Ingestion

- **Obrazy:** bloki `image` (base64 lub URL; JPEG, PNG, GIF, WebP); obraz przed tekstem, którego dotyczy; koszt rośnie z rozmiarem.
- **PDF:** bloki `document` (base64, URL, `file_id`); model czyta tekst i obrazy stron; `citations` dla ugruntowanych odpowiedzi.
- **Files API:** wgraj raz, odwołuj się przez `file_id` w wielu zapytaniach.
- **Batches API:** ok. 50% taniej, wyniki do 24 h; sprawdzaj `processing_status` do `ended`; łącz wyniki po `custom_id`; typy: `succeeded`, `errored`, `canceled`, `expired`.

### Najważniejsze do zapamiętania

1. Jasny prompt z kontekstem i powodami > krzykliwe reguły.
2. Tagi XML oddzielają dane od instrukcji.
3. Opis narzędzia to najważniejsza część jego definicji.
4. Wszystkie `tool_result` w jednej wiadomości; błędy jako `is_error: true`.
5. Bloki myślenia odsyłaj bez zmian.
6. Kontekst: mały, trafny, z cache'owanym stałym prefiksem.
7. Agent tylko wtedy, gdy prostszy poziom nie wystarczy — z limitami i bramkami.
8. Pamięć agenta = zewnętrzny magazyn + notatki; traktuj jako dane.
