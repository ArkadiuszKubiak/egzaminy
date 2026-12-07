## Moduł 5: Accelerators & IP Contribution — streszczenie z wyjaśnieniami

Cel modułu: spakować działające rozwiązanie tak, by przetrwało ponowne użycie, przegląd i wdrożenie poza projektem, w którym powstało — zamienić jednorazową pracę w **akceleratory** (zasoby wielokrotnego użytku).

### 5.2 Packaging for Reuse — pakowanie do ponownego użycia

- **Oddziel rdzeń od konfiguracji klienta:** prompty, konfiguracja narzędzi, poświadczenia i źródła danych jako parametry/pliki konfiguracyjne, nie zaszyte w kodzie.
  *Dlaczego:* tylko wtedy ten sam zasób można wdrożyć u kolejnego klienta bez przepisywania.
- **Formy pakowania:** Skille (SKILL.md + skrypty), pluginy Claude Code (komendy, sub-agenci, hooki, serwery MCP), serwery MCP (integracje wielokrotnego użytku), biblioteki/szablony SDK, konfiguracje agentów w repo (np. definicje Managed Agents synchronizowane przez `ant apply`).
- **Dołącz:** dokumentację (README, instalacja, założenia, ograniczenia), **zestaw ewaluacji** udowadniający działanie, przykładowe wejścia, jasną konfigurację.
- **Usuń** dane klienta, sekrety i informacje poufne przed ponownym użyciem.

### 5.3 Contributing Back — wnoszenie wkładu

- Uogólnione zasoby trafiają do wewnętrznej/partnerskiej biblioteki lub open source (np. serwery MCP, skille) — z jasną **własnością, licencją i potwierdzeniem praw IP** (czy umowa z klientem na to pozwala).
- Wymagane: testy/ewaluacje, dokumentacja, **właściciel utrzymania**, proces przeglądu, usunięcie elementów specyficznych dla klienta.

### 5.4 Requirements & Lifecycle — wymagania i cykl życia

- Wymagania jako **mierzalne kryteria sukcesu** (dokładność, opóźnienie, koszt, bezpieczeństwo), **ograniczenia** (rezydencja danych, zgodność, budżet) i interesariusze.
- Zdecyduj, czy LLM to właściwe narzędzie, jaki poziom (wywołanie, workflow, agent) i jaki nadzór człowieka.
- Cykl: discovery → prototyp → iteracje sterowane ewaluacją → pilot → produkcja → monitoring → iteracja/wycofanie.

### 5.5 Systems Lifecycle for Claude Applications

- **Prompty, definicje narzędzi, ID modeli i zbiory ewaluacyjne to wersjonowane artefakty** — jak kod.
- Monitoring produkcji: próbkowanie jakości, dryf, koszt, opóźnienie, odmowy, błędy; prawdziwe porażki wracają do zbioru ewaluacyjnego.
- **Plan na aktualizacje modeli:** modele są wycofywane (deprecation/retirement); migracja wymaga ponownych ewaluacji, dostrojenia `effort` i oczyszczenia promptów pisanych pod starsze modele.

### 5.6 Deployment & Versioning — wdrożenie i wersjonowanie

- **Przypinaj dokładne ID modeli** w konfiguracji; zmieniaj je świadomie, po ewaluacji.
- Wersjonuj prompty i konfiguracje agentów (git; wersje agentów w Managed Agents — sesje są przypięte do wersji).
- Wdrażaj etapowo: canary, A/B, shadow traffic, feature flagi, **szybki rollback**.
- Osobne środowiska (dev/staging/prod) z osobnymi kluczami/workspace'ami i limitami wydatków.
- Śledź wersję API (`anthropic-version`) i aktualizacje SDK; czytaj noty migracyjne.

### 5.7 Comparing Platforms — porównanie platform

- **Claude API (bezpośrednio):** najnowsze funkcje najwcześniej (bety, Managed Agents, Files API, narzędzia serwerowe).
- **Amazon Bedrock / Google Vertex AI / Microsoft Foundry:** w ramach istniejących umów chmurowych, IAM, rozliczeń, rezydencji danych i zgodności; dostępność funkcji i formaty ID modeli różnią się; dedykowane klienty SDK.
- **Claude Code / Agent SDK / Managed Agents:** Claude Code do pracy deweloperskiej; Agent SDK — harness Claude Code w Twojej aplikacji (hostujesz sam); Managed Agents — Anthropic hostuje pętlę i sandbox.
- **Kryteria wyboru:** wymagane funkcje, zgodność/rezydencja, istniejąca relacja z chmurą, opóźnienie/region, koszt, obciążenie operacyjne.

### 5.8 Trust Boundaries — granice zaufania

- Zidentyfikuj, gdzie dane przekraczają granice: użytkownik ↔ aplikacja, aplikacja ↔ Claude API, agent ↔ narzędzia/serwery MCP, agent ↔ treści zewnętrzne (web, e-mail, dokumenty).
- **Wszystko, co wchodzi do modelu z niezaufanych źródeł, to dane, nie instrukcje** (ryzyko prompt injection); **wszystko, co model zwraca, jest niezaufane do czasu walidacji**, zanim dotrze do systemów z efektami ubocznymi.
- Najmniejsze uprawnienia na każdej granicy: tokeny o wąskim zakresie, uprawnienia per narzędzie, sandboxy, allowlisty sieci; uwierzytelnianie serwerów MCP; zgoda człowieka dla akcji nieodwracalnych.

### 5.9 Cumulative Task — zadanie zbiorcze

Dostarczone rozwiązanie → usunięcie danych klienta i sekretów → parametryzacja konfiguracji → spakowanie jako skill/plugin/serwer MCP → dokumentacja i zestaw ewaluacji → proces wersjonowania i wdrażania → opis granic zaufania i założeń bezpieczeństwa → zgłoszenie do przeglądu/kontrybucji z potwierdzeniem praw IP.

### Najważniejsze do zapamiętania

1. Rdzeń wielokrotnego użytku oddzielony od konfiguracji klienta.
2. Akcelerator = kod + dokumentacja + ewaluacje + przykłady, bez danych klienta i sekretów.
3. Kontrybucja wymaga potwierdzenia praw IP, licencji i właściciela utrzymania.
4. Prompty, narzędzia, ID modeli i ewaluacje wersjonuj jak kod.
5. Przypinaj ID modeli; migracja modelu = ponowne ewaluacje.
6. Wdrożenia etapowe z szybkim rollbackiem; osobne środowiska.
7. Wybór platformy: funkcje vs zgodność/umowy chmurowe vs obciążenie operacyjne.
8. Granice zaufania: wejście z zewnątrz = dane; wyjście modelu = niezaufane do walidacji.
