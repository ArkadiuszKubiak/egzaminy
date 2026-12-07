## Moduł 1: Production Integration, Reliability & Knowledge Grounding — streszczenie z wyjaśnieniami

Cel modułu: utrzymać niezawodność integracji z Claude działających na dużym wolumenie, a także pipeline'ów wyszukiwania, mimo awarii, migracji i zmian modeli.

### 1.1 Web search — odpowiedzi ze stron, którym ufasz

- **Narzędzie serwerowe:** `{"type": "web_search_20260318", "name": "web_search"}` w `tools`. Claude sam decyduje, kiedy szukać. Wyszukiwanie wykonuje API, a wyniki wracają w tej samej odpowiedzi jako bloki `web_search_tool_result`. Nie piszesz pętli wykonującej narzędzie.
  *Dlaczego:* mniej kodu po Twojej stronie, ale kontrolę sprawujesz parametrami, a nie własnym kodem wyszukiwania.
- **Web fetch** (`web_fetch_20260318`) pobiera pełną treść strony, ale tylko dla adresów URL, które już są w rozmowie.
- **Dynamiczne filtrowanie:** warianty `_20260209` i nowsze (Claude 4.6+) filtrują wyniki kodem, zanim trafią do kontekstu, co oszczędza tokeny.
- **Zaufane źródła:** `allowed_domains` ogranicza wyszukiwanie do listy serwisów, a `blocked_domains` wyklucza serwisy. Używa się jednego albo drugiego, nigdy obu naraz. Subdomeny są objęte.
  *Pułapka:* „poproś model w prompcie, żeby korzystał tylko z oficjalnych stron” to prośba, a nie mechanizm. Mechanizmem jest `allowed_domains`.
- **`max_uses`** ogranicza liczbę wyszukiwań w jednym zapytaniu, czyli koszt i ryzyko pętli. Płacisz za każde wyszukiwanie oraz za tokeny wyników.
- **Cytaty:** odpowiedzi oparte na wynikach mają cytaty (URL, tytuł, cytowany fragment). Pokazuj je użytkownikom i loguj.
- **Błędy nie rzucają wyjątku:** dostajesz HTTP 200, a `content` jest obiektem błędu (np. `max_uses_exceeded`), a nie listą wyników. Sprawdź typ przed indeksowaniem.
- **`pause_turn`:** długa tura narzędzia serwerowego może się zatrzymać. Wyślij rozmowę ponownie, z treścią asystenta, żeby Claude dokończył.

### 1.2 CI/CD — integracja i wdrażanie

- **Prompty i konfiguracje jako kod:** prompty systemowe, schematy narzędzi, ID modeli, `effort` i konfiguracje agentów trzyma się w repozytorium, przechodzą review i wdraża się je pipeline'em. Zmiana promptu to wdrożenie.
- **Przypinaj dokładne ID modelu** (np. `claude-opus-5-5`). Aktualizacja modelu ma być świadomą, zrecenzowaną zmianą.
- **Bramka ewaluacyjna w CI:** każdy PR zmieniający prompt, narzędzia lub model uruchamia ewaluacje. Merge lub wdrożenie jest blokowane, gdy wynik spada poniżej progu albo poniżej baseline'u o więcej niż szum.
  *Dlaczego:* bez bramki regresje jakości trafiają na produkcję niezauważone.
- **Sekrety w CI:** klucze trzyma się w sejfie sekretów CI, osobno dla każdego środowiska (osobne klucze lub workspace'y dla dev, staging i prod). Lepsze są krótkotrwałe poświadczenia (Workload Identity Federation) niż długowieczne klucze.
- **Stopniowe wdrażanie:** ruch cieniowy (shadow), canary, feature flagi, szybki rollback. Przed poszerzeniem rolloutu porównuje się jakość, opóźnienie, koszt i błędy.
- **Managed Agents jako kod:** definicje w plikach synchronizowane przez `ant apply`. Agenci są wersjonowani, a sesje przypinają się do konkretnej wersji, więc rollback polega na wskazaniu poprzedniej wersji.

### 1.3 Niezawodność przy dużym wolumenie

- **Klasy błędów:**
  - 429: respektuj `retry-after`,
  - 529 i 5xx: ponów z wykładniczym backoffem i jitterem,
  - 400: popraw zapytanie, nie ponawiaj,
  - 401/403: problem z poświadczeniami, alarm.
- **Jedna warstwa ponowień:** SDK już ponawia (`max_retries=2`). Ponowienia dodane też w kodzie, kolejce i gatewayu mnożą się i tworzą *retry storm*.
- **Idempotencja narzędzi** (klucze idempotencji), żeby ponowienie nie wysłało maila dwa razy ani nie obciążyło karty dwa razy.
- **Circuit breaker i tryb zdegradowany:** przy skoku błędów przestań zasypywać API zapytaniami. Serwuj odpowiedź z cache, tańszy model albo kolejkę zadań.
- **Odmowy:** `stop_reason: "refusal"` przychodzi z HTTP 200, nie jako wyjątek. Server-side `fallbacks` ponawiają odrzucone zapytanie na innym modelu w tym samym wywołaniu.
- **Timeouty:** streamuj długie odpowiedzi. Timeouty są ponawiane, więc łączny czas może wynieść `timeout × (max_retries+1)`.
- **Batches API** dla pracy niepilnej (~50% taniej). Wyniki przychodzą w dowolnej kolejności, więc kluczem jest `custom_id`. Wyniki `errored` i `expired` obsługuje się pojedynczo.
- **Limity** liczone są per organizacja i model (RPM, ITPM, OTPM). Wyrównuj skoki ruchu limitem współbieżności po stronie klienta.

### 1.4 Retrieval i migracje

- **Ugruntowanie (grounding):** dokumenty w tagach XML lub blokach `document`, instrukcja „odpowiadaj tylko z dokumentów, przyznaj, gdy brak odpowiedzi”, Citations dla weryfikowalnych cytatów.
  *Pułapka:* Citations nie działają razem z structured outputs (`output_config.format`).
- **Najpierw jakość wyszukiwania:** większość złych odpowiedzi RAG wynika z wyszukiwania, nie z generowania. Recall@k mierzy się osobno od jakości odpowiedzi. Pomagają wyszukiwanie hybrydowe (embeddingi + BM25), kontekstowe nagłówki chunków i reranking.
- **Aktualność:** reindeksuj po zmianie źródła i zapisuj wersję oraz datę dokumentu w metadanych. Szybko zmieniające się fakty lepiej brać z web search ograniczonego do zaufanych domen.
- **Migracja modelu:**
  1. przeczytaj breaking changes,
  2. przelicz tokeny przez `count_tokens`, jeśli zmienił się tokenizer,
  3. dostrój `effort`,
  4. uruchom pełne ewaluacje,
  5. wdrażaj kolejno: shadow → canary → całość, ze starym ID gotowym do rollbacku.
- **Deprecjacje:** śledź daty wycofania modeli. Migrację planuje się przed wycofaniem, nie po nim.

### Najważniejsze do zapamiętania

1. Zaufane źródła wymusza `allowed_domains` (albo `blocked_domains`), nie prośba w prompcie. Koszt kontroluje `max_uses`.
2. Błędy web search przychodzą jako HTTP 200 z obiektem błędu w treści.
3. Prompt, model i konfiguracja to kod: review, wersjonowanie, bramka ewaluacyjna w CI.
4. Przypinaj ID modelu. Upgrade to osobna, zrecenzowana zmiana z ewaluacjami, shadow i canary.
5. Jedna warstwa ponowień, backoff z jitterem, idempotentne narzędzia, circuit breaker.
6. Zawsze sprawdzaj `stop_reason`. `refusal` to nie wyjątek, ratunkiem są server-side `fallbacks`.
7. W RAG najpierw mierz i poprawiaj wyszukiwanie, potem generowanie.
