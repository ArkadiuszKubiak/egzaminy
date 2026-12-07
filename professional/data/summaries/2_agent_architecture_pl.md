## Moduł 2: Advanced Agent Architecture & Orchestration — streszczenie z wyjaśnieniami

Cel modułu: orkiestrować trwałe systemy wieloagentowe i rozwijać architekturę na podstawie dowodów z produkcji.

### 2.1 Subagenci

- **Czym są:** osobna instancja Claude z **własnym oknem kontekstu**, własnym promptem, ograniczonym zestawem narzędzi i opcjonalnie innym modelem. Orkiestrator deleguje zadanie, a subagent oddaje tylko **skondensowany wynik**. W Claude Code definiuje się ich w plikach Markdown z frontmatterem YAML (`name`, `description`, `tools`, `model`) w `.claude/agents/` (projekt) lub `~/.claude/agents/` (użytkownik).
- **Po co:**
  1. izolacja kontekstu: przeszukiwanie, czytanie logów i dziesiątek plików dzieje się poza głównym wątkiem,
  2. równoległość: niezależne zadania idą jednocześnie,
  3. specjalizacja: wąski prompt i minimalne narzędzia per rola,
  4. koszt: tańszy model do czytania.
  *Dlaczego ważne:* rodzic widzi wniosek, a nie zrzuty plików.
- **Koszty:** każdy subagent startuje „na zimno” i odtwarza kontekst. Systemy wieloagentowe mnożą łączne zużycie tokenów i dodają nowe tryby awarii: zdublowana praca, konflikty edycji, gubienie szczegółów w streszczeniach.
- **Projektowanie:**
  - konkretny `description`, który mówi, **kiedy** go użyć (od tego zależy automatyczna delegacja),
  - jedna odpowiedzialność,
  - minimalne narzędzia (recenzent dostaje Read/Grep/Glob, bez Write/Bash),
  - jawny **kontrakt wyjścia**: co zwrócić, w jakim formacie, z dowodami lub ścieżkami.
- **Brief delegacji musi być samowystarczalny:** subagent nie widzi rozmowy rodzica. Podaj cel, kontekst, ograniczenia, definicję „gotowe” i format wyniku.
  *Pułapka:* „zrób to, o czym rozmawialiśmy” zostawia subagenta bez kontekstu.
- **Kiedy nie używać:** do małych zadań na kilka wywołań, do ściśle powiązanych sekwencyjnych edycji tych samych plików, ani gdy rodzic i tak potrzebuje surowych szczegółów.
- **Wzorce:** orchestrator-workers, fan-out/fan-in, pipeline, subagent-weryfikator. Hierarchia ma być płytka.

### 2.2 Tool use

- **Pętla:**
  1. Claude zwraca bloki `tool_use` (`stop_reason: "tool_use"`),
  2. Twój kod je wykonuje,
  3. w następnej wiadomości użytkownika odsyłasz `tool_result` z pasującym `tool_use_id`,
  4. powtarzasz do `end_turn`.
- **Wywołania równoległe:** **wszystkie** wyniki w **jednej** wiadomości. Błąd zgłaszasz przez `is_error: true`, nie pomijając wyniku.
- **Narzędzia klienckie a serwerowe:** web search, web fetch i code execution działają po stronie Anthropic. Tool Runner (SDK) automatyzuje pętlę. Ręczna pętla jest lepsza, gdy potrzebujesz zatwierdzeń, własnego logowania lub warunkowego wykonania.
- **Niezawodność:** `strict: true` gwarantuje wejście zgodne ze schematem. Wymuszony `tool_choice` (`any`/`tool`) zwraca 400 na Opus 5.5 i Sonnet 5.5, więc stosuje się `auto` z instrukcją albo structured outputs.
- **Skala:** tool search (`defer_loading: true`) przy wielu narzędziach. Programmatic tool calling trzyma wyniki pośrednie poza kontekstem.

### 2.3 Managed Agents

- **Czym są:** Anthropic hostuje pętlę agenta **i** kontener per sesja (bash, pliki, kod). Tworzysz raz wersjonowanego **Agenta** (model, prompt, narzędzia, skille, MCP), a potem uruchamiasz **Sesje**, które się do niego odwołują i strumieniują zdarzenia.
- **Pierwszy agent:** definicje w plikach (`ant apply`), sesja z zapisanym ID agenta, obsługa `tool_confirmation` dla narzędzi wymagających zgody, koniec po przejściu w stan idle. Nigdy nie tworzy się agenta w ścieżce obsługi żądania.
- **Kontrolki:**
  - polityki uprawnień (`always_allow` / `always_ask` / `auto`),
  - sieć `limited` z `allowed_hosts`,
  - **vault** (sekret wstawiany na wyjściu, a sandbox widzi tylko placeholder),
  - budżet sesji w dolarach,
  - memory stores, harmonogramy (cron), outcomes (grader z rubryką), workflowy wieloagentowe.
- **Kiedy nie:** gdy musisz sam hostować obliczenia, potrzebujesz ZDR/HIPAA albo platforma nie wspiera Managed Agents. Wtedy Messages API i własna pętla.

### 2.4 Zarządzanie kontekstem

- **Kontekst to budżet:** każda tura wysyła całą historię, więc koszt wejścia rośnie z każdą turą. Nieistotny materiał obniża trafność (context rot).
- **Techniki:**
  - krótkie wyniki narzędzi o wysokiej wartości (paginacja, filtrowanie),
  - context editing (`clear_tool_uses_20250919`) czyści stare wyniki,
  - kompakcja (`compact_20260112`, w Claude Code `/compact`) streszcza historię,
  - notatki i pamięć w plikach,
  - subagenci do eksploracji,
  - tool search.
- **Caching a edycja kontekstu:** stały prefiks jest tani (odczyt ~0,1×), ale każda edycja wczesnego kontekstu unieważnia cache od tego miejsca.
  *Pułapka:* „dodam timestamp na początku promptu systemowego” wyłącza caching.

### 2.5 Skille

- **Budowa:** folder z `SKILL.md` (frontmatter `name` + `description`, potem instrukcje) plus skrypty, szablony i pliki referencyjne.
- **Progressive disclosure:** na starcie ładowana jest tylko nazwa i opis, treść dopiero gdy skill jest potrzebny, a pliki tylko na żądanie. Dzięki temu wiele skilli niewiele kosztuje.
- **Opis to wyzwalacz:** musi mówić, co skill robi **i kiedy go użyć**. Ogólnikowy opis sprawia, że skill nigdy się nie uruchamia albo uruchamia się nie tam, gdzie trzeba.
- **Wiedza instytucjonalna:** checklisty wydań, zasady marki, runbooki, konwencje danych, osobliwości wewnętrznych API. Spisuje się je raz, wersjonuje i recenzuje. Kroki deterministyczne idą do skryptów, nie do prozy.
- **Udostępnianie:**
  - osobiste: `~/.claude/skills/`,
  - projektowe: `.claude/skills/` w repozytorium,
  - przez pluginy (marketplace),
  - Skills API dla Claude API i Managed Agents.
- **Walidacja:**
  - struktura: frontmatter i pliki, do których skill się odwołuje, istnieją,
  - testy wyzwalania: prompty, które powinny i które nie powinny go uruchomić,
  - ewaluacje wyników,
  - bezpieczeństwo skryptów,
  - ponowna walidacja po zmianie modelu.

### 2.6 Pluginy

- **Czym są:** paczka dla Claude Code ze skillami, komendami, subagentami, hookami i konfiguracjami serwerów MCP, z manifestem `.claude-plugin/plugin.json`. Instaluje się je z **marketplace** komendą `/plugin`.
- **Po co:** jednolite środowisko dla całego zespołu i wersjonowane aktualizacje.
- **Governance:**
  - managed settings ograniczają dozwolone marketplace'y i pluginy,
  - przed zatwierdzeniem przejrzyj hooki i serwery MCP pluginu (uruchamiają kod),
  - przypinaj wersje.

### Najważniejsze do zapamiętania

1. Subagent = osobny kontekst + wąskie narzędzia + kontrakt wyjścia. Zysk: izolacja i równoległość. Koszt: więcej tokenów i zimny start.
2. Brief dla subagenta musi być samowystarczalny. `description` decyduje o delegacji.
3. Wyniki narzędzi równoległych odsyła się w jednej wiadomości, a błędy przez `is_error: true`.
4. Managed Agents: wersjonowany Agent → Sesje. Vault zamiast sekretów w sandboxie, polityki uprawnień, budżety sesji.
5. Kontekst to budżet: kompakcja, czyszczenie wyników narzędzi, notatki, subagenci. Stabilny prefiks dla cache.
6. Skill: opis = wyzwalacz, progressive disclosure, wiedza instytucjonalna wersjonowana jak kod.
7. Plugin to paczka skilli, komend, agentów, hooków i MCP z marketplace. Przed dopuszczeniem przejdź governance i review.
