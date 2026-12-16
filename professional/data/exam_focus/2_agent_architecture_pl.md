## 🎯 Moduł 2 — najważniejsze tematy na egzamin

**Domena egzaminu:** Advanced Agent Architecture and Orchestration. Oficjalna waga nie jest znana, ale to najdłuższy kurs w ścieżce (11 lekcji), więc należy spodziewać się wielu pytań. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Kiedy subagent, a kiedy nie

**Scenariusz:** agent ma przeanalizować logi z 40 mikroserwisów i wskazać wspólną przyczynę błędów. Pojedynczy agent zapełnia kontekst po kilkunastu serwisach i zaczyna gubić szczegóły.

**Poprawna odpowiedź:** orkiestrator + subagenci. Każdy subagent analizuje część serwisów we **własnym, czystym kontekście** i zwraca krótkie podsumowanie z dowodami. Orkiestrator łączy wnioski.

- Subagent ma sens, gdy praca jest **szeroka, równoległa, głównie do odczytu i daje się odizolować** (research, przegląd wielu plików, analiza logów).
- Zysk: kontekst orkiestratora zostaje czysty, części mogą biec równolegle.
- Koszt: więcej tokenów łącznie (każdy subagent ma własny prompt i zimny start) i dodatkowy etap koordynacji.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Większe okno kontekstu”**: dłuższy kontekst dalej się „zaśmieca” (context rot) i kosztuje w każdej turze.
- **„Subagent do każdego małego kroku”**: narzut (prompt, zimny start, podsumowanie) przewyższa zysk.
- **„Kilku subagentów edytujących te same pliki równolegle”**: konflikty zapisu. Sekwencyjne edycje tych samych plików robi jeden agent.

**Jak rozpoznać:** „dużo niezależnych źródeł”, „kontekst się przepełnia”, „równolegle” → subagenci. „Mała zmiana”, „kolejne kroki zależą od siebie”, „ten sam plik” → jeden agent.

---

#### 2. Projekt subagenta

**Scenariusz:** zespół dodał subagenta „code-reviewer”, ale główny agent prawie nigdy go nie wywołuje, a gdy wywoła, wyniki są chaotyczne.

**Poprawna odpowiedź:** dobrze opisany subagent ma cztery elementy:

```markdown
---
name: code-reviewer
description: Use after code changes to review the diff for bugs, security
  issues and missing tests. Not for style (the linter handles it).
tools: Read, Grep, Glob
---
Return: a ranked list of findings, each with file:line, evidence and a fix.
```

1. **`description` mówi, *kiedy* go użyć** (i kiedy nie). To po nim model decyduje o delegowaniu.
2. **Minimalne narzędzia**: recenzent tylko do odczytu, bez `Edit` i `Bash`.
3. **Kontrakt wyjścia**: format, dowody, ścieżki i linie, żeby orkiestrator mógł działać na wyniku.
4. **Samowystarczalny brief** przy wywołaniu: subagent nie widzi rozmowy rodzica, więc dostaje cel, kontekst i kryteria.

**Dlaczego błędne odpowiedzi są błędne:**
- **„description: helpful reviewer”**: nie mówi, kiedy go użyć, więc model go nie wybiera.
- **„Pełne uprawnienia na wszelki wypadek”**: większy zasięg szkód bez potrzeby.
- **Brief „kontynuuj zadanie”**: subagent nie zna kontekstu.

**Jak rozpoznać:** „subagent nie jest wywoływany” → `description`. „Robi za dużo / niebezpiecznie” → narzędzia. „Wyniki bezużyteczne” → kontrakt wyjścia i brief.

---

#### 3. Zarządzanie kontekstem w długich pętlach

**Scenariusz:** agent badawczy wykonuje 60 wywołań narzędzi. Koszt rośnie z każdą turą, a po ok. 40 turach odpowiedzi odwołują się do nieaktualnych wyników.

**Poprawna odpowiedź:** ograniczaj to, co trafia do kontekstu, i czyść to, co jest już niepotrzebne:
- **przycinanie i paginacja wyników narzędzi** (tylko potrzebne pola),
- **context editing**: usuwanie starych wyników narzędzi,
- **kompakcja**: streszczenie historii, gdy kontekst urośnie,
- **notatki w plikach / pamięć**: trwałe ustalenia poza kontekstem,
- **subagenci** do odizolowanej pracy,
- **tool search** (`defer_loading`), gdy narzędzi jest bardzo dużo.

*Dlaczego:* każda tura wysyła całą historię, więc koszt rośnie kwadratowo z liczbą tur, a stare wyniki rozpraszają model.

**Uwaga na cache:** zmiany na początku kontekstu unieważniają cache prefiksu. Czyszczenie i kompakcja mają swój koszt, więc robi się je, gdy zysk jest większy.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Większy model / wyższy `effort`”**: drożej, a problem zostaje.
- **„Restart agenta co 10 tur”**: traci postęp.

**Jak rozpoznać:** „koszt rośnie z każdą turą”, „jakość spada po wielu wywołaniach” → higiena kontekstu.

---

#### 4. Managed Agents a własna pętla

**Scenariusz:** firma chce agenta, który przez wiele godzin pracuje na repozytorium w sandboxie, używa sekretów do wewnętrznych API i ma budżet na sesję. Zespół jest mały i nie chce utrzymywać infrastruktury.

**Poprawna odpowiedź:** **Managed Agents**: hostowany harness i sandbox, z:
- **wersjonowaną definicją agenta** (tworzoną raz, nie przy każdym żądaniu),
- **sesjami** jako jednostką pracy,
- **vault** na sekrety: sandbox dostaje tylko placeholder, a sekret jest podstawiany przy wyjściu,
- **politykami uprawnień** dla narzędzi,
- **budżetami sesji** (koszt, czas).

**Kiedy własna pętla (Messages API / Agent SDK):** wymagania typu ZDR, praca na własnej infrastrukturze, pełna kontrola nad pętlą, bardzo prosty przypadek.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Sekrety w system prompcie”**: model je widzi i może je ujawnić.
- **„`agents.create` przy każdym żądaniu”**: brak wersjonowania, zbędny narzut.
- **„Własny harness, bo zawsze daje więcej kontroli”**: przy małym zespole to koszt utrzymania bez korzyści.

**Jak rozpoznać:** „długie zadania”, „sandbox”, „bez własnej infrastruktury”, „sekrety” → Managed Agents z vault. „ZDR”, „on-prem” → własna pętla.

---

#### 5. Skille jako wiedza instytucjonalna

**Scenariusz:** każdy w zespole inaczej przygotowuje release notes. Firma chce, żeby Claude robił to zawsze według firmowego procesu.

**Poprawna odpowiedź:** **skill** (`SKILL.md` + ewentualne skrypty i szablony) z precyzyjnym opisem:

```markdown
---
name: release-notes
description: Use when preparing release notes or a changelog for a version.
  Follows the company template and pulls merged PRs since the last tag.
---
```

- **Opis to wyzwalacz**: model widzi tylko nazwę i opis, a pełną treść wczytuje dopiero wtedy, gdy skill pasuje (**progressive disclosure**). Dzięki temu wiele skilli kosztuje mało kontekstu.
- Skill zapisuje **wiedzę instytucjonalną** w jednym miejscu, wersjonowanym i przeglądanym.
- **Walidacja** przed dystrybucją (np. w pluginie): poprawna struktura, czy skill wyzwala się na właściwe prośby (i nie wyzwala na niewłaściwe), ewaluacje wyników.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Opis: useful tools”**: nigdy się nie wyzwoli trafnie.
- **„Cały proces wkleić do CLAUDE.md”**: zajmuje kontekst w każdej sesji, nawet gdy niepotrzebny.
- **„Każdy wkleja instrukcję do promptu sam”**: niespójne.

**Jak rozpoznać:** „powtarzalny proces”, „wiedza zespołu”, „spójnie” → skill. „Skill się nie uruchamia” → opis.

---

### Wysokie prawdopodobieństwo

#### 6. Mechanika tool use

**Scenariusz:** pętla narzędzi działa niestabilnie: model czasem ponawia te same wywołania, a czasem „zapomina” o wyniku.

**Poprawna odpowiedź:** wszystkie wyniki równoległych wywołań w **jednej** wiadomości user (po jednym `tool_result` na `tool_use_id`). Błąd narzędzia zwracaj jako `tool_result` z `is_error: true` i opisem (nie pomijaj go). `strict: true` wymusza zgodność wejścia ze schematem. Na najnowszych modelach wymuszony `tool_choice` zwraca 400, więc model prowadzi się opisem i instrukcją.

**Pułapka:** pominięcie nieudanego wywołania. Model nie wie, co się stało, i zgaduje.

#### 7. Pluginy i governance

**Scenariusz:** firma chce rozprowadzić zestaw skilli, komend, agentów, hooków i serwerów MCP do 200 programistów.

**Poprawna odpowiedź:** **plugin** w firmowym **marketplace**. Managed settings ograniczają dozwolone marketplace'y i serwery MCP. Hooki i serwery MCP przechodzą review, bo uruchamiają kod z uprawnieniami użytkownika.

**Pułapka:** instalowanie pluginów z dowolnych źródeł albo kopiowanie plików ręcznie każdemu.

#### 8. Ewolucja architektury na podstawie dowodów

**Scenariusz:** zespół projektuje system z 6 agentami od pierwszego dnia, „żeby był skalowalny”.

**Poprawna odpowiedź:** zacznij od najprostszego (jedno wywołanie, workflow albo jeden agent). Złożoność (subagenci, równoległość) dodawaj, gdy **trace'y i ewaluacje** pokazują konkretne wąskie gardło: przepełniony kontekst, czas, potrzebę specjalizacji.

**Pułapka:** „więcej agentów = lepiej”. Mnożą się tokeny, tryby awarii i trudność debugowania.

---

### Typowe pułapki

- „Dodajmy więcej agentów, będzie lepiej”. Często wystarczy lepszy kontekst albo narzędzie.
- Subagent z pełnymi uprawnieniami do zapisu „na wszelki wypadek”.
- Brief „kontynuuj zadanie” bez kontekstu.
- Opis skilla typu „przydatne narzędzia” nigdy nie wywoła skilla.
- Dynamiczne dane (czas, ID żądania) na początku promptu systemowego rozbijają cache.
- Tworzenie agenta (`agents.create`) przy każdym żądaniu zamiast raz, z wersjonowaniem.
- Sekrety w prompcie zamiast w vault.
