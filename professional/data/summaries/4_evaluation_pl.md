## Moduł 4: Evaluation Engineering & Quality Assurance — streszczenie z wyjaśnieniami

Cel modułu: budować systemy ewaluacji, kalibrować sędziów LLM i uzależniać od nich wydania.

### 4.1 Ciągłe ewaluacje w CI

- **Ewaluacja składa się z czterech części:**
  1. zbiór: reprezentatywne wejścia, przypadki brzegowe, adwersarialne i wszystkie dawne błędy z produkcji,
  2. harness: ten sam prompt, narzędzia i konfiguracja co na produkcji,
  3. grader: ocena kodem, sędzia LLM albo człowiek,
  4. próg, który blokuje wydanie.
- **Kolejność graderów:** kod (dokładne dopasowanie, regex, schemat JSON, testy, asercje na wywołania narzędzi), potem sędzia LLM z rubryką, a na końcu człowiek (złoty standard, do kalibracji).
- **Kiedy uruchamiać:** każda zmiana promptu, opisów narzędzi, modelu, `effort`, konfiguracji retrieval albo kodu agenta uruchamia ewaluacje w CI. Nocne przebiegi na pełnym zbiorze łapią powolny dryf.
- **Bramkowanie:**
  - twarde porażki na krytycznych przypadkach (bezpieczeństwo, zgodność, schemat),
  - spadek wyniku względem baseline'u gałęzi głównej większy niż szum.
  Wyniki zapisuje się per commit.
- **Szum:** wyniki różnią się między przebiegami. Zmierz wariancję (powtórzenia, przedziały ufności bootstrap) i dobierz próg.
  *Pułapka:* 50 przypadków nie wykryje różnicy 2 punktów.
- **Koszt CI:** szybki podzbiór „smoke” na każdy PR, pełny zbiór nocą lub przed wydaniem, Batches API dla dużych przebiegów, tańszy sędzia, jeśli kalibracja to uzasadnia.
- **Zanieczyszczenie:** przypadki z ewaluacji nie mogą trafiać do promptu jako przykłady few-shot. Trzymaj zbiór held-out.
- **Ewaluacje agentów:** oceniaj wynik (stan końcowy: testy przechodzą, zgłoszenie poprawnie zaktualizowane) i ograniczenia (zakazane narzędzia, liczba kroków, koszt), a nie dokładną ścieżkę. Poprawnych ścieżek bywa wiele.

### 4.2 Narzędzia, które Claude wybiera trafnie

- **Wybór narzędzia da się mierzyć:** zbiór promptów z oczekiwanym narzędziem (albo „bez narzędzia”) pozwala policzyć trafność wyboru i poprawność argumentów.
- **Nazwy i opisy:**
  - nazwy jednoznaczne, z przestrzenią nazw (`jira_search_issues` a `github_search_issues`),
  - opis mówi, co narzędzie robi, **kiedy go używać, a kiedy nie**, co znaczą parametry, z formatami, przykładami i ograniczeniami.
  *Dlaczego:* opis narzędzia działa jak prompt i najbardziej wpływa na wybór.
- **Mniej, lepszych narzędzi:** łącz narzędzia, które zawsze występują w łańcuchu (np. `schedule_event` zamiast trzech osobnych). Unikaj niemal-duplikatów.
- **Schemat:** typy, enumy, pola wymagane, wzorce, `strict: true`. Nazwy parametrów mają mówić same za siebie (`user_id`, a nie `id`).
- **Odpowiedzi dla modelu:**
  - treściwe (nazwy, a nie same UUID),
  - paginacja ze wskazówką („20 z 340, zawęź filtrem X”),
  - **błędy z instrukcją naprawy** (`is_error: true`).
- **Iteracja na dowodach:** czytaj transkrypty błędów (złe narzędzie, złe argumenty, zbędne wywołania), poprawiaj opisy, uruchamiaj ewaluację wyboru ponownie.

### 4.3 Kalibracja sędziego LLM

- **Rubryka:** konkretne kryteria (wymagane fakty, zakazane twierdzenia, format), skala z opisanymi poziomami, najlepiej odpowiedź wzorcowa. Uzasadnienie przed oceną. Skala binarna lub krótka jest stabilniejsza niż 1–10.
- **Kalibracja:**
  1. etykiety ludzi, najlepiej 2+ oceniających ze zmierzoną zgodnością,
  2. porównanie sędziego z ludźmi (zgodność, kappa Cohena, macierz pomyłek),
  3. poprawki rubryki,
  4. ponowna kontrola po każdej zmianie modelu sędziego lub rubryki.
- **Biasy:**
  - pozycji (w porównaniach parami zamieniaj kolejność),
  - długości,
  - preferencji własnych odpowiedzi (inny lub mocniejszy model sędziego, kontrola ludzi),
  - pobłażliwości.
  Jedno kryterium na wywołanie sędziego zmniejsza zamieszanie.
- **Parami a punktowo:** porównanie parami służy do wyboru wersji, ocena punktowa z rubryką do bezwzględnych bramek.
- **Sędzia jest wersjonowanym artefaktem:** jego zmiana to zmiana miernika, którą trzeba zwalidować, zanim zacznie bramkować wydania.

### Najważniejsze do zapamiętania

1. Ewaluacja = zbiór + harness produkcyjny + grader + próg. Uruchamia ją każda zmiana promptu, narzędzi lub modelu.
2. Kod > sędzia LLM z rubryką > człowiek (kalibracja).
3. Bramka: twarde przypadki krytyczne plus spadek ponad zmierzony szum.
4. Błędy z produkcji stają się przypadkami testowymi. Bez zanieczyszczania promptu przykładami z ewaluacji.
5. Agentów ocenia się po wyniku i ograniczeniach, nie po dokładnej trajektorii.
6. Narzędzia: jednoznaczne nazwy, opisy „kiedy tak, a kiedy nie”, mniej narzędzi, `strict: true`, błędy z instrukcją naprawy, ewaluacja wyboru.
7. Sędzia: rubryka z kotwicami, kalibracja z ludźmi, kontrola biasów, wersjonowanie.
