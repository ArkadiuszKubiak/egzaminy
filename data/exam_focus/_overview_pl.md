## Egzamin CCDV-F — co warto wiedzieć

Źródło: oficjalny *Claude Certified Developer – Foundations Exam Guide*, wersja 1.1 (listopad 2026).

### Format

| | |
|---|---|
| Liczba pytań | **53** |
| Typ pytań | jednokrotnego **i wielokrotnego wyboru** — w pytaniu jest napisane, ile odpowiedzi zaznaczyć |
| Czas | **120 minut** (ok. 2 min 15 s na pytanie) |
| Próg zaliczenia | **720** w skali 100–1000 |
| Wynik | zaliczony/niezaliczony + procent poprawnych odpowiedzi w każdej domenie |
| Ważność | 12 miesięcy, bezpłatne odnowienie (test bez nadzoru) |
| Powtórki | po 14, 30, a potem 90 dniach; maks. 4 podejścia w ciągu 12 miesięcy |

### Wagi domen (plan egzaminu)

| # | Domena | Waga | Moduły kursu |
|---|---|---|---|
| 2 | **Applications and Integration** | **33,1%** | 1, 2, 3, 5 |
| 5 | **Model Selection and Optimization** | **16,8%** | 1, 4 |
| 1 | **Agents and Workflows** | **14,7%** | 2, 5 |
| 6 | Prompt and Context Engineering | 11,0% | 2 |
| 8 | Tools and MCPs | 10,6% | 2, 3 |
| 7 | Security and Safety | 8,1% | 3, 4 |
| 3 | Claude Code | 3,1% | 3 |
| 4 | Eval, Testing, and Debugging | 2,6% | 4 |

Trzy pierwsze domeny to **ok. 65% egzaminu**. Największe pojedyncze umiejętności: Claude Application Design (8,6%), Software Engineering Foundations (7,4%), Claude API Mechanics (6,8%), Technical Fundamentals (6,1%), Agent Construction (5,3%), LLM Fundamentals (5,2%).

### Styl pytań (na podstawie oficjalnych przykładów)

- Krótki **scenariusz** (2–3 zdania) z konkretnym ograniczeniem, np. „koszt jest najważniejszy, wyniki potrzebne rano”.
- Pytanie: *„Which approach best fits the requirement?”*, *„Which mitigation is most effective?”*.
- Błędne odpowiedzi są wiarygodne, ale mają jedną z cech:
  - **ignorują kluczowe ograniczenie** (np. szybkość, gdy liczy się koszt),
  - opierają się na **kontroli, której nie da się wyegzekwować** („poproś użytkowników, żeby…”),
  - zawierają **słowa absolutne** („regardless of quality”, „can reach any API”, „always”),
  - **mylą parametry** (np. temperatura nie ma związku z prompt injection).

### Strategia odpowiadania

1. Najpierw znajdź w scenariuszu **ograniczenie** (koszt, opóźnienie, bezpieczeństwo, ponowne użycie, utrzymanie).
2. Odrzuć opcje, które go nie adresują albo są „prośbą” zamiast mechanizmu.
3. Uważaj na opcje z „always”, „never”, „any”, „regardless”.
4. W pytaniach wielokrotnego wyboru zaznacz **dokładnie tyle**, ile podano.
5. **Nie zgaduj po długości.** W 3 oficjalnych przykładach poprawna odpowiedź akurat była najdłuższa, ale to za mała próba, żeby na tym polegać. W tej aplikacji długość odpowiedzi jest celowo losowa.

### Tematy z planu słabiej pokryte w modułach kursu

Warto je powtórzyć osobno:
- **Software Engineering Foundations (7,4%)** — REST API, JSON, programowanie asynchroniczne, kontrola wersji (git), SDLC, code review, refaktoryzacja małej i dużej skali.
- **Frameworki agentowe** — Strands, LangGraph, PydanticAI (do czego służą, kiedy warto).
- **Interfejsy Claude** — jak Claude interpretuje instrukcje w Claude Code, Desktop, claude.ai, API i SDK.
- **Fast mode**, websockets, higiena sesji, zależności pluginów.
