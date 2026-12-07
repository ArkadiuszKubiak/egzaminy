## Moduł 1: MSO Foundations — streszczenie z wyjaśnieniami

Ten moduł daje fundament pod resztę kursu: jak zachowuje się model językowy, jak dobrać model i poziom rozumowania, w jakich trybach go używać i jak technicznie się z nim łączyć.

### 1.1 How LLMs Behave — jak zachowują się modele

- **Tokeny** — model czyta i pisze tokeny (fragmenty tekstu), nie znaki ani słowa. W języku angielskim to średnio ok. 3–4 znaki; polski, kod i JSON zużywają więcej tokenów na słowo.
  *Dlaczego to ważne:* w tokenach liczone są ceny, limity zapytań (rate limits), opóźnienie i okno kontekstu. Do liczenia używaj endpointu `count_tokens`, nie zewnętrznych tokenizerów.
- **Okno kontekstu jako stały budżet** — wszystko w jednym zapytaniu (prompt systemowy, definicje narzędzi, cała historia, dokumenty, obrazy, a także odpowiedź i myślenie modelu) dzieli jedno okno (obecnie 1M tokenów).
  *Dlaczego to ważne:* więcej kontekstu = wyższy koszt i opóźnienie, a nieistotne treści rozpraszają uwagę modelu („context rot”). Kontekst trzeba kurować, a nie wrzucać wszystko.
- **Bezstanowość** — Messages API niczego nie pamięta między zapytaniami. Rozmowa wieloturowa działa, bo klient za każdym razem odsyła całą historię.
  *Pułapka:* „model zapamiętał to z poprzedniego zapytania” — nie, to Twoja aplikacja musiała to odesłać.
- **Niedeterministyczność** — model generuje token po tokenie; identyczne zapytania mogą dać różne odpowiedzi. Niezawodność buduje się promptem, structured outputs, walidacją i ewaluacjami, nie liczeniem na identyczny wynik.
- **Sampling** — `temperature`, `top_p`, `top_k` zostały usunięte w nowych modelach/wersjach API (zwracają błąd 400). Zachowanie steruje się promptem i parametrem `effort`.
- **Halucynacje** — model może pewnie podać nieprawdę. Ograniczanie: osadzanie w dostarczonych dokumentach, pozwolenie na „nie wiem”, cytaty / funkcja Citations, weryfikacja krytycznych wyników.
- **`max_tokens`** — twardy limit długości odpowiedzi, o którym model nie wie. Przekroczenie daje `stop_reason: "max_tokens"` i uciętą odpowiedź. Nie zaniżaj go (ok. 16K bez streamingu, ok. 64K ze streamingiem).

### 1.2 Models & Reasoning — modele i rozumowanie

- **Rodzina modeli:** Opus (najmocniejszy ogólny, domyślny do złożonej pracy), Sonnet (balans szybkości, ceny i inteligencji), Haiku (najszybszy i najtańszy, do prostych zadań o dużym wolumenie i sub-agentów), Fable (najbardziej zaawansowany, droższy od Opus).
- **Wybór modelu:** zacznij od najmocniejszego, ustal poprzeczkę jakości na ewaluacji, potem sprawdź, czy tańszy model lub niższy `effort` ją utrzymuje. Licz **koszt ukończonego zadania**, nie pojedynczego zapytania.
- **Identyfikatory modeli** — używaj dokładnych ID (np. `claude-opus-5-5`). Models API zwraca okno kontekstu, limit wyjścia i możliwości modelu.
- **Adaptive thinking** — `thinking: {type: "adaptive"}`: model sam decyduje, ile myśleć przed odpowiedzią. Stary `budget_tokens` jest przestarzały / usunięty w nowych modelach.
- **Effort** — `output_config.effort` (`low` → `max`) wymienia dokładność na tokeny i czas. Niski dla klasyfikacji i czatu, wysoki dla trudnego kodu i agentów.
- **Wyświetlanie myślenia** — domyślnie pominięte (`omitted`); `display: "summarized"` daje podsumowanie. Myślenie jest płatne jak tokeny wyjściowe niezależnie od wyświetlania.
- **Odmowy** — klasyfikator bezpieczeństwa może zatrzymać odpowiedź: HTTP 200 z `stop_reason: "refusal"`. Zawsze sprawdzaj `stop_reason`, zanim odczytasz treść.

### 1.3 Prompting Modes — tryby używania modelu

- **Prompt systemowy vs tura użytkownika:** system = rola, zasady, stały kontekst; tura użytkownika = konkretne zadanie i zmienne dane. Stałe treści na początku (pomaga cache'owaniu).
- **Zero-shot vs few-shot:** przykłady (różnorodne, poprawne, w tagach `<example>`) silnie kształtują format i obsługę przypadków brzegowych.
- **Pojedyncze wywołanie → workflow → agent:** zaczynaj od najprostszego poziomu. Agent tylko, gdy zadanie jest otwarte i trudne do wyspecyfikowania z góry.
- **Structured outputs** — `output_config.format` ze schematem JSON (lub `messages.parse()` z Pydantic) gwarantuje poprawny JSON. Lepsze niż prośba „odpowiedz w JSON”.
- **Prefill usunięty** — wypełnianie początku odpowiedzi asystenta zwraca 400 w obecnych modelach; zamiast tego structured outputs lub instrukcje.
- **Interaktywnie vs wsadowo:** streaming do czatu; Message Batches API do pracy niepilnej (ok. 50% taniej, wyniki asynchronicznie, w dowolnej kolejności — łącz po `custom_id`).

### 1.4 Technical Substrate — warstwa techniczna

- **Dostęp:** oficjalne SDK (Python, TypeScript, Java, Go, Ruby, C#, PHP), REST (`POST /v1/messages` z nagłówkami `x-api-key` i `anthropic-version`), platformy chmurowe (Bedrock, Vertex AI, Foundry) z własnymi klientami i formatami ID modeli.
- **Uwierzytelnianie:** klucz z `ANTHROPIC_API_KEY`, nigdy wpisany w kod.
- **Kształt zapytania i odpowiedzi:** `model`, `max_tokens`, `messages`, opcjonalnie `system`, `tools`, `thinking`, `output_config`. Odpowiedź to lista bloków (`text`, `thinking`, `tool_use`…) — sprawdzaj `.type`. `usage` raportuje tokeny.
- **Streaming (SSE):** zdarzenia `message_start` → `content_block_*` → `message_delta` → `message_stop`. Używaj przy długich odpowiedziach (unikasz timeoutów) i w UI. Helpery SDK (`get_final_message()`) składają wynik.
- **Async:** `AsyncAnthropic` do równoległych zapytań.
- **Błędy:** 400 (popraw zapytanie, nie ponawiaj), 401/403 (klucz/uprawnienia), 429 (limit — respektuj `retry-after`), 500/529 (ponów z wykładniczym backoffem). SDK domyślnie ponawia 2 razy. Łap konkretne wyjątki, od najbardziej szczegółowych.
- **Stop reasons:** `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal` — każda integracja powinna je obsługiwać.

### 1.5 Funkcje SDK i parametry wywołań — ściąga

#### Klient i konfiguracja

| Element | Co robi | Na co uważać |
|---|---|---|
| `anthropic.Anthropic()` | Klient synchroniczny; klucz z `ANTHROPIC_API_KEY` | Nie wpisuj klucza w kod |
| `anthropic.AsyncAnthropic()` | Klient asynchroniczny (`await`) | Do aplikacji async (FastAPI itp.) |
| `max_retries=` | Liczba automatycznych ponowień (domyślnie 2) | Ponawia 408/409/429/5xx i błędy sieci, nie 400 |
| `timeout=` | Timeout zapytania (Python: sekundy, domyślnie 10 min) | Timeouty też są ponawiane — czas całkowity może się zwielokrotnić |
| `client.with_options(timeout=..., max_retries=...)` | Nadpisanie ustawień dla jednego wywołania | Nie zmienia ustawień globalnych |
| `base_url=` / `ANTHROPIC_BASE_URL` | Inny adres API (np. proxy) | Dla Bedrock/Vertex/Foundry używaj ich dedykowanych klientów |

#### Główne metody

| Metoda | Zastosowanie |
|---|---|
| `client.messages.create(...)` | Podstawowe wywołanie Messages API (zwraca `Message`) |
| `client.messages.create(..., stream=True)` | Surowy strumień zdarzeń SSE |
| `client.messages.stream(...)` (context manager) | Helper streamingu: `stream.text_stream`, `stream.get_final_message()` |
| `client.messages.parse(..., output_format=PydanticModel)` | Structured outputs z walidacją; wynik w `response.parsed_output` |
| `client.messages.count_tokens(...)` | Liczy tokeny wejścia (`input_tokens`) dla tych samych parametrów co `create` |
| `client.messages.batches.create(requests=[...])` | Batch: lista `{custom_id, params}` |
| `client.messages.batches.retrieve(id)` | Status (`processing_status`: `in_progress` → `ended`) i `request_counts` |
| `client.messages.batches.results(id)` | Wyniki (dowolna kolejność — łącz po `custom_id`) |
| `client.messages.batches.cancel(id)` | Anulowanie batcha |
| `client.models.list()` / `client.models.retrieve(id)` | Lista modeli i ich możliwości (`max_input_tokens`, `max_tokens`, `capabilities`) |
| `client.files.upload(...)` | Files API — zwraca `id` używane jako `file_id` |
| `client.beta.messages.*` | Funkcje beta; parametr `betas=[...]` (nagłówek `anthropic-beta`) |

#### Parametry `messages.create`

| Parametr | Wymagany | Znaczenie i pułapki |
|---|---|---|
| `model` | tak | Dokładne ID, np. `claude-opus-5-5`; przypinaj w konfiguracji |
| `max_tokens` | tak | Twardy limit wyjścia (wliczając myślenie); model o nim nie wie |
| `messages` | tak | Lista `{role: "user"/"assistant", content}`; zaczyna się od `user`; `content` = string lub lista bloków |
| `system` | nie | Prompt systemowy: string lub lista bloków tekstowych (np. z `cache_control`). **Nie** jako wiadomość z rolą `system` na początku `messages` |
| `stop_sequences` | nie | Lista ciągów, po których generowanie się zatrzymuje → `stop_reason: "stop_sequence"`, pole `stop_sequence` |
| `stream` | nie | `True` = odpowiedź jako SSE |
| `tools` | nie | Definicje narzędzi: `name`, `description`, `input_schema`, opcjonalnie `strict: true`; także narzędzia serwerowe (`type`, `name`) |
| `tool_choice` | nie | `auto` (domyślnie), `none`; `any`/`tool` odrzucane w najnowszych modelach; `disable_parallel_tool_use: true` = maks. jedno wywołanie |
| `thinking` | nie | `{type: "adaptive"}` (+ opcjonalnie `display: "summarized"`); `budget_tokens` przestarzały/odrzucany |
| `output_config` | nie | `effort` (`low`…`max`) oraz `format` (`{type: "json_schema", schema: ...}`) dla structured outputs |
| `cache_control` | nie | `{type: "ephemeral"}` — na poziomie zapytania (auto-caching) lub na bloku; opcjonalnie `ttl: "1h"` (domyślnie 5 min); maks. 4 punkty |
| `metadata` | nie | Np. `user_id` (nieprzejrzysty identyfikator użytkownika końcowego, bez PII) |
| `service_tier` | nie | Wybór poziomu obsługi (np. `auto` / `standard_only`) |
| `inference_geo` | nie | Lokalizacja inferencji (gdzie wspierana) |
| `temperature`, `top_p`, `top_k` | — | **Usunięte** w obecnych modelach/wersjach API (400) |

#### Odpowiedź (`Message`)

- `id`, `type: "message"`, `role: "assistant"`, `model`.
- `content` — lista bloków: `text`, `thinking`, `tool_use` (`id`, `name`, `input`), bloki narzędzi serwerowych itd. Zawsze sprawdzaj `block.type`.
- `stop_reason` — `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal`; `stop_sequence` — który ciąg zatrzymał; `stop_details` — tylko przy `refusal`.
- `usage` — `input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`.

#### Bloki treści wejściowej

- `{"type": "text", "text": ...}`
- `{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": ...}}` lub `source.type: "url"`
- `{"type": "document", "source": {...}}` — PDF/tekst (base64, URL lub `{"type": "file", "file_id": ...}`); `citations: {enabled: true}`
- `{"type": "tool_result", "tool_use_id": ..., "content": ..., "is_error": false}` — w turze `user`

#### Wyjątki SDK (od najbardziej szczegółowych)

`BadRequestError` (400) · `AuthenticationError` (401) · `PermissionDeniedError` (403) · `NotFoundError` (404) · `RateLimitError` (429) · `InternalServerError` (≥500) → wszystkie dziedziczą po `APIStatusError` (`status_code`, `message`); osobno `APIConnectionError` (sieć) i `APITimeoutError`.

### Najważniejsze do zapamiętania

1. Wszystko liczy się w tokenach: koszt, limity, okno kontekstu.
2. API jest bezstanowe — historię odsyła klient.
3. Kontekst to budżet: mniej, ale trafniej.
4. Najpierw najmocniejszy model i ewaluacja, potem optymalizacja kosztu.
5. Adaptive thinking + `effort` zamiast `budget_tokens` i parametrów samplingu.
6. Structured outputs zamiast „proszę o JSON” i zamiast prefill.
7. Zawsze sprawdzaj `stop_reason`; 429/5xx ponawiaj z backoffem, 400 nie.
8. Długie odpowiedzi → streaming; praca niepilna → Batches API.
