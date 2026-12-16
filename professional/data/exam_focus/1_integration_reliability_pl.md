## 🎯 Moduł 1 — najważniejsze tematy na egzamin

**Domena egzaminu:** Production Integration, Reliability, and Knowledge Grounding. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek na podstawie opisu domeny i lekcji kursu.

Każdy temat ma ten sam układ: typowy **scenariusz** z pytania, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać** na egzaminie.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Zaufane źródła w web search

**Scenariusz:** asystent ma odpowiadać wyłącznie na podstawie dokumentacji producenta (`docs.vendor.com`) i strony regulatora (`regulator.gov`). Użytkownik musi widzieć, skąd jest informacja, a koszt ma być pod kontrolą.

**Poprawna odpowiedź:** `allowed_domains` + cytaty + `max_uses`.

```python
tools=[{
    "type": "web_search_20260318",
    "name": "web_search",
    "allowed_domains": ["docs.vendor.com", "regulator.gov"],
    "max_uses": 3
}]
```

- **`allowed_domains`** to lista dozwolonych serwisów. Filtr działa **po stronie serwera**, więc wyniki z innych domen w ogóle nie trafiają do modelu. To mechanizm, a nie prośba. Model nie może go „zignorować”, nawet gdy użytkownik albo treść strony próbuje go do tego namówić.
- **Cytaty.** Odpowiedź oparta na web search zawiera cytaty (URL, tytuł, przytoczony fragment). Aplikacja je pokazuje, więc odpowiedź da się zweryfikować.
- **`max_uses`** ogranicza liczbę wyszukiwań w jednym żądaniu. Każde wyszukiwanie jest płatne osobno, poza tokenami, a wyniki zwiększają liczbę tokenów wejściowych.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Dopisz w system prompcie: korzystaj tylko z…”**: prośba, a nie egzekwowanie. Narzędzie dalej zwraca wyniki z całego internetu. To klasyczna pułapka: **prośba zamiast mechanizmu**.
- **`blocked_domains` z „podejrzanymi” stronami**: blacklista zamiast whitelisty. Nie da się wypisać wszystkich niezaufanych stron. `blocked_domains` pasuje do innego scenariusza: „szukaj wszędzie, ale omijaj konkretne serwisy”.
- **`allowed_domains` i `blocked_domains` naraz**: API na to nie pozwala, a żądanie kończy się błędem. Brzmi jak „podwójne zabezpieczenie”, ale przy whiteliście blacklista nic nie wnosi.

**Jak rozpoznać:** „**tylko** z”, „wyłącznie”, „zaufane źródła”, „regulacje” → `allowed_domains`. „Koszt”, „skala” → `max_uses`. „Weryfikowalność”, „audyt” → cytaty.

---

#### 2. Bramka ewaluacyjna w CI/CD

**Scenariusz:** zespół zmienił prompt systemowy i w produkcji spadła jakość odpowiedzi. Nikt tego nie zauważył przed wdrożeniem. Jak temu zapobiec?

**Poprawna odpowiedź:** ewaluacje uruchamiane automatycznie w CI przy każdej zmianie promptu, modelu, `effort` lub schematu narzędzia. Wynik poniżej baseline'u (z marginesem na szum) **blokuje merge lub wdrożenie**.

```yaml
on:
  pull_request:
    paths: ["prompts/**", "tools/**", "config/model.yaml"]
jobs:
  eval:
    steps:
      - run: python evals/run.py --suite smoke --fail-below-baseline 0.02
```

- Prompty, opisy narzędzi i konfiguracja modelu są **wersjonowane jak kod** (w repozytorium, przez PR).
- Szybki zestaw smoke przy PR, pełny zestaw nocą albo przed wydaniem (np. przez Batches, taniej).
- Przypadki krytyczne (bezpieczeństwo, zgodność) to twarde testy: jeden błąd = stop.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Ręczne testy kilku przykładów przed wdrożeniem”**: nie skaluje się i jest niepowtarzalne.
- **„Monitorujmy produkcję i cofajmy, gdy użytkownicy zgłoszą problem”**: wykrywa po fakcie, gdy szkoda już się stała. Monitoring uzupełnia bramkę, ale jej nie zastępuje.
- **„Ewaluacje raz w miesiącu”**: zmiany między uruchomieniami przechodzą bez kontroli.

**Jak rozpoznać:** „zmiana promptu / modelu zepsuła produkcję”, „zapobiec regresji” → bramka ewaluacyjna w CI, blokująca, porównanie z baseline'em.

---

#### 3. Bezpieczna migracja na nowy model

**Scenariusz:** wyszedł nowy, mocniejszy model. Firma chce go użyć w produkcyjnym agencie obsługującym klientów.

**Poprawna odpowiedź:** migracja etapami, oparta na dowodach:
1. **Przypięte ID modelu** w konfiguracji (nie „najnowszy”), żeby zmiana była świadoma.
2. **Release notes i breaking changes**: np. na nowych modelach odrzucany `budget_tokens`, prefill, wymuszony `tool_choice`.
3. **`count_tokens`** przy zmianie tokenizera: ten sam tekst może dać inną liczbę tokenów, a więc inny koszt i inne limity.
4. **Ponowne strojenie `effort`**: domyślne wartości i kalibracja poziomów różnią się między modelami.
5. **Pełne ewaluacje** na nowym modelu.
6. **Shadow → canary → rollout**: najpierw równoległe uruchomienie bez wpływu na użytkowników, potem mały procent ruchu z monitoringiem, potem całość.
7. **Stare ID gotowe do rollbacku** (flaga konfiguracyjna).

**Dlaczego błędne odpowiedzi są błędne:**
- **„Przełączmy 100% ruchu od razu, bo nowy model jest mocniejszy”**: brak dowodów na Twoim zadaniu, a mocniejszy w benchmarkach nie znaczy lepszy u Ciebie.
- **„Alias zawsze na najnowszy model”**: zmiana zachowania bez kontroli i bez możliwości wskazania przyczyny regresji.
- **„Zostańmy na starym na zawsze”**: stare modele są wycofywane, a migracja i tak przyjdzie.

**Jak rozpoznać:** „nowy model”, „aktualizacja”, „wycofanie modelu” → przypięte ID, ewaluacje, shadow/canary, rollback.

---

#### 4. Ponowienia i idempotencja

**Scenariusz:** w godzinach szczytu aplikacja dostaje błędy 429 i 529. Zespół dodał ponowienia w aplikacji, kolejce i gatewayu, a awaria się pogłębiła.

**Poprawna odpowiedź:** ponawiaj właściwe błędy, we właściwy sposób, w jednej warstwie.

| Kod | Znaczenie | Co robić |
|---|---|---|
| 429 | rate limit | czekaj zgodnie z `retry-after`, potem ponów |
| 529 / 5xx | przeciążenie / błąd serwera | backoff wykładniczy z jitterem |
| 400 | błędne żądanie | **nie ponawiaj**, napraw żądanie |
| 401 / 403 | autoryzacja | nie ponawiaj, sprawdź klucz i uprawnienia |

- **SDK już ponawia** (domyślnie kilka prób z backoffem, konfigurowalne `max_retries`). Dodatkowe ponowienia w innych warstwach mnożą liczbę prób (3 × 3 × 3 = 27) i dobijają przeciążony system.
- **Jitter** rozprasza ponowienia w czasie, żeby wszyscy klienci nie wrócili w tej samej sekundzie.
- **Idempotencja narzędzi z efektami ubocznymi**: ponowienie żądania nie może dwa razy wysłać e-maila ani obciążyć karty. Klucz idempotencji albo sprawdzenie „czy już zrobione”.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Ponawiaj natychmiast, bez opóźnienia”**: wzmacnia przeciążenie.
- **„Ponawiaj 400, aż przejdzie”**: to samo żądanie zawsze da ten sam błąd.
- **„Ponowienia na każdej warstwie dla pewności”**: mnożenie prób.

**Jak rozpoznać:** „429”, „529”, „przeciążenie”, „duplikaty akcji po ponowieniu” → `retry-after`, backoff z jitterem, jedna warstwa, idempotencja.

---

### Wysokie prawdopodobieństwo

#### 5. Wynik, który nie jest wyjątkiem

**Scenariusz:** aplikacja traktuje każdą odpowiedź HTTP 200 jako sukces, a użytkownicy dostają puste lub dziwne odpowiedzi.

**Poprawna odpowiedź:** sprawdzaj treść odpowiedzi, nie tylko kod HTTP:
- **`stop_reason: "refusal"`**: model odmówił (HTTP 200). Obsłuż to w UI, rozważ server-side `fallbacks` na inny model.
- **Błąd web search** wraca jako obiekt błędu w `content` (HTTP 200), a nie jako wyjątek. Kod musi go rozpoznać.
- **`pause_turn`**: długa praca narzędzi serwerowych została wstrzymana. Wyślij odpowiedź z powrotem, żeby model kontynuował.
- **`max_tokens`**: odpowiedź ucięta. Nie traktuj jej jako kompletnej.

**Pułapka:** „HTTP 200 = sukces”. Na egzaminie poprawna odpowiedź prawie zawsze sprawdza `stop_reason`.

#### 6. Diagnoza RAG

**Scenariusz:** asystent RAG odpowiada błędnie na pytania o konkretne procedury.

**Poprawna odpowiedź:** najpierw sprawdź **wyszukiwanie**: czy właściwy fragment był w wynikach (recall@k). Dopiero gdy był, a odpowiedź dalej jest zła, poprawiaj prompt lub model. Narzędzia naprawy wyszukiwania: wyszukiwanie hybrydowe (słowa kluczowe + wektory), reranking, lepszy chunking, metadane (wersja dokumentu, data).

**Pułapka:** zmiana modelu albo temperatury, zanim zmierzysz, czy model w ogóle dostał właściwy kontekst.

#### 7. Batches dla dużych wolumenów

**Scenariusz:** nocne przetwarzanie 100 000 dokumentów, wyniki potrzebne rano.

**Poprawna odpowiedź:** Message Batches API: ok. 50% taniej, wyniki asynchronicznie i **w dowolnej kolejności**, więc łączy się je po **`custom_id`**. Wyniki `errored` i `expired` obsługujesz pojedynczo (ponów tylko te).

**Pułapka:** zakładanie, że wyniki wrócą w kolejności wysłania, albo ponawianie całej paczki z powodu kilku błędów.

#### 8. Sekrety i środowiska w CI/CD

**Scenariusz:** pipeline wdrażający używa jednego klucza API dla dev, staging i produkcji, zapisanego w zmiennej repozytorium.

**Poprawna odpowiedź:** osobne klucze i workspace'y per środowisko (izolacja kosztów, limitów i uprawnień), klucze w sejfie sekretów, krótkotrwałe poświadczenia (np. workload identity federation zamiast stałych kluczy), rotacja.

**Pułapka:** klucz w kodzie, w pliku workflow albo jeden klucz „do wszystkiego”.

---

### Typowe pułapki

- „Przejdźmy na nowy model od razu dla 100% ruchu, bo jest mocniejszy”. Brak ewaluacji, shadow i canary.
- Ponowienia na każdej warstwie (aplikacja + kolejka + gateway + SDK) mnożą liczbę prób i pogłębiają awarię.
- Ponawianie 400 „aż przejdzie”.
- „Dopisz do promptu, żeby korzystał tylko z zaufanych stron” zamiast `allowed_domains`.
- Szukanie przyczyny złych odpowiedzi RAG w temperaturze lub w modelu, zanim zmierzy się wyszukiwanie.
- Citations razem z `output_config.format` zwracają 400.
