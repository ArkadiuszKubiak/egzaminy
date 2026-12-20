## Egzamin CCDV-P — co warto wiedzieć

Źródło: lista kursów przygotowawczych *Claude Certified Developer – Professional Prep Courses*. **Oficjalnego przewodnika egzaminacyjnego (format, wagi domen, próg zaliczenia) nie udało się znaleźć**, więc te pola są puste. Uzupełnij je, gdy przewodnik będzie dostępny.

### Format

| | |
|---|---|
| Liczba pytań | **70** (wg pełnego testu próbnego zgodnego z przewodnikiem v1.0) |
| Typ pytań | jednokrotny wybór i **select two** (ok. 14 z 70); select two daje punkt tylko za obie poprawne odpowiedzi |
| Czas | **120 minut** (ok. 1 min 45 s na pytanie) |
| Próg zaliczenia | nieznany (egzamin próbny w aplikacji przyjmuje 72%, jak w Foundations) |

### Domeny i moduły aplikacji

| Moduł | Domena | Lekcje kursu |
|---|---|---|
| 1 | Production Integration, Reliability, and Knowledge Grounding | 2 |
| 2 | Advanced Agent Architecture and Orchestration | 11 |
| 3 | Observability and Production Monitoring | 3 |
| 4 | Evaluation Engineering and QA | 2 |
| 5 | Runtime Guardrails and Production Security | 9 |
| 6 | Advanced Debugging and Incident Response | 4 |
| 7 | Agent Fleet Operations for Software Delivery | 8 |
| 8 | Cost and Latency Optimization at Scale | 6 |

Wagi nie są znane. Liczba lekcji to tylko wskazówka, ile materiału obejmuje domena.

### Czym Professional różni się od Foundations

- **Produkcja zamiast podstaw:** niezawodność, monitoring, bezpieczeństwo w czasie działania, reagowanie na incydenty, koszt w skali.
- **Flota agentów:** wiele sesji, harmonogramy, CI/CD, governance customizacji.
- **Decyzje oparte na pomiarze:** ewaluacje, metryki, koszt udanego zadania.

### Styl pytań w tej aplikacji

- Scenariusz z konkretnym ograniczeniem (koszt, opóźnienie, bezpieczeństwo, brak nadzoru, skala).
- Błędne odpowiedzi zwykle:
  - **ignorują ograniczenie** ze scenariusza,
  - opierają się na **prośbie zamiast mechanizmu** („poproś model, żeby…”, „dopisz do CLAUDE.md”) tam, gdzie potrzebne jest egzekwowanie (hook, uprawnienia, CI, managed settings),
  - **usuwają człowieka** z decyzji o wysokiej stawce (merge, deploy, P1),
  - leczą **objaw zamiast przyczyny**,
  - zawierają **słowa absolutne** („always”, „regardless”, „never”).

### Strategia odpowiadania

1. Znajdź w scenariuszu **ograniczenie** i **stawkę** (co się stanie przy błędzie).
2. Preferuj **mechanizmy deterministyczne** (hooki, uprawnienia, managed settings, CI) nad instrukcjami w prompcie, gdy chodzi o bezpieczeństwo i zgodność.
3. Preferuj rozwiązania **mierzalne** (ewaluacja, metryki, `usage`) nad „na oko”.
4. Najpierw tanie i bezpieczne dźwignie, potem kompromisy.
5. **Nie zgaduj po długości.** W tej aplikacji długość poprawnej odpowiedzi jest celowo zróżnicowana.
