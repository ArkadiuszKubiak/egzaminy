## 🎯 Moduł 6 — najważniejsze tematy na egzamin

**Domena egzaminu:** Advanced Debugging and Incident Response. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Izolowanie przyczyny w systemie wieloagentowym

**Scenariusz:** system z orkiestratorem i trzema subagentami od czwartku daje błędne raporty. W tym tygodniu zmieniono prompt orkiestratora, jedno narzędzie i wersję modelu.

**Poprawna odpowiedź:** metodycznie, krok po kroku:
1. **Trace'y**: znajdź **pierwszy krok, który odbiegł od oczekiwań** (a nie ostatni, gdzie błąd jest widoczny).
2. **Replay** z nagranymi wynikami narzędzi: powtórz przebieg deterministycznie, bez zależności od zewnętrznych systemów.
3. **Bisekcja zmian**: cofaj zmiany **pojedynczo** (prompt, narzędzie, model), żeby wskazać winną.
4. **Jedna zmiana naraz** przy poprawce.

**Typowe przyczyny w systemach agentowych:**
- niekompletny brief dla subagenta,
- połknięty błąd narzędzia (wynik pusty zamiast `is_error`),
- utrata szczegółów przy kompakcji,
- ucięcie (`max_tokens`),
- niezamierzona zmiana wersji.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Cofnijmy wszystkie trzy zmiany naraz”**: problem zniknie, ale nie wiesz, która zmiana go spowodowała, więc wróci przy ponownym wdrożeniu.
- **„Zmieńmy model na mocniejszy”**: bez diagnozy to strzał w ciemno.
- **„Dopiszmy do promptu ‘bądź dokładny’”**: nie dotyczy przyczyny.

**Jak rozpoznać:** „kilka zmian”, „nie wiadomo, co” → trace'y, replay, bisekcja, jedna zmiana naraz.

---

#### 2. Automatyczny triage z alarmem tylko dla P1

**Scenariusz:** zespół on-call dostaje 400 alertów dziennie. Firma chce, żeby Claude robił triage, a człowieka budził **tylko przy P1**.

**Poprawna odpowiedź:**
- **rubryka ważności** (co to jest P1, P2, P3, z przykładami),
- **structured output**: klasyfikacja jako JSON ze schematem (`severity`, `confidence`, `evidence`),
- **decyzja o powiadomieniu w kodzie**, a nie w modelu:

```python
result = triage(alert)          # structured output: severity, confidence, evidence
if result.severity == "P1" or result.confidence < 0.7 or rule_based_p1(alert):
    page_oncall(alert, result)  # w razie wątpliwości: eskaluj
else:
    create_ticket(alert, result)
```

- **w razie wątpliwości eskalacja** (niska pewność = alarm),
- **pewne sygnały wywołują alarm regułą**, bez modelu (np. „baza produkcyjna niedostępna”),
- **najważniejsza metryka: recall P1**: pominięty P1 jest dużo droższy niż fałszywy alarm.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Model sam wysyła page przez narzędzie”**: niedeterministyczne i trudne do audytu.
- **„Optymalizujmy precyzję, żeby było mniej fałszywych alarmów”**: kosztem przegapionych P1.
- **„Agent może sam zamykać incydenty i wyciszać alerty”**: usuwa człowieka z decyzji o wysokiej stawce.

**Jak rozpoznać:** „tylko P1”, „budzić człowieka” → structured output + decyzja w kodzie + eskalacja przy niepewności + recall.

---

#### 3. Mitygacja przed przyczyną

**Scenariusz:** po wdrożeniu nowej wersji promptu 30% odpowiedzi agenta jest błędnych. Klienci to widzą.

**Poprawna odpowiedź:** **najpierw zatrzymaj szkodę**: rollback do poprzedniej wersji, fallback albo wyłączenie funkcji flagą. Analiza przyczyny **potem**, na spokojnie, z zachowanymi logami i trace'ami.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Najpierw znajdźmy przyczynę, potem zdecydujemy”**: klienci dalej dostają błędne odpowiedzi.
- **„Szybka poprawka promptu na produkcji”**: niesprawdzona zmiana w trakcie incydentu może pogorszyć sytuację.

**Jak rozpoznać:** „trwa incydent”, „klienci są dotknięci” → rollback/flaga/fallback, potem analiza.

---

#### 4. Claude w diagnozie incydentu

**Scenariusz:** firma chce, żeby Claude pomagał on-callowi analizować logi i metryki podczas incydentów.

**Poprawna odpowiedź:**
- **dostęp tylko do odczytu** do logów, metryk i dashboardów,
- **hipotezy z dowodami**: każde twierdzenie z cytatem z logu lub metryki (żeby człowiek mógł sprawdzić),
- **działania naprawcze za zgodą człowieka** albo jako wąskie, zatwierdzone kroki runbooka (np. restart konkretnej usługi).

**Dlaczego błędne odpowiedzi są błędne:**
- **„Pełne uprawnienia do produkcji, żeby szybciej naprawiał”**: zasięg szkód w najgorszym możliwym momencie.
- **„Ufamy wnioskom bez dowodów”**: model może się mylić z dużą pewnością.

**Jak rozpoznać:** „Claude pomaga w incydencie” → read-only + dowody + człowiek zatwierdza akcje.

---

### Wysokie prawdopodobieństwo

#### 5. Postmortem

**Scenariusz:** Claude ma przygotować szkic postmortemu na podstawie kanału incydentowego, logów i osi czasu.

**Poprawna odpowiedź:** struktura: **blameless** (systemy i procesy, nie winni ludzie), oś czasu w **UTC**, wpływ (kto, jak długo, ile), przyczyna i czynniki sprzyjające, **konkretne działania z właścicielami i terminami**. Szkic AI **weryfikuje człowiek** przed publikacją (fakty, liczby, godziny).

**Pułapka:** działanie naprawcze typu „zachować większą ostrożność” albo publikacja szkicu bez weryfikacji.

#### 6. Incydent w obsłudze klienta

**Scenariusz:** agent wsparcia przez dwa dni obiecywał klientom zwroty, do których nie mieli prawa.

**Poprawna odpowiedź:** znajdź wszystkie dotknięte rozmowy (logi), napraw sytuację wobec klientów, zamień błąd w **przypadek ewaluacyjny**, a regułę biznesową przenieś **do kodu narzędzia** (np. narzędzie zwrotu sprawdza uprawnienie), a nie tylko do promptu.

**Pułapka:** poprawka tylko w prompcie, bez ewaluacji i bez egzekwowania w narzędziu.

#### 7. Rozróżnianie warstw

**Scenariusz:** agent odpowiada błędnie. Gdzie jest defekt?

**Poprawna odpowiedź:** sprawdź warstwy po kolei:
- **integracja**: błędy API, ucięcia, timeouty,
- **orkiestracja**: brief, kolejność, kompakcja,
- **narzędzie**: zły lub pusty wynik, połknięty błąd,
- **model**: rozumowanie na poprawnym kontekście.

Poprawka trafia tam, gdzie jest defekt.

**Pułapka:** „zmieńmy model”, gdy narzędzie zwraca puste wyniki.

---

### Typowe pułapki

- „Zmieńmy model na mocniejszy”, zanim wiadomo, w której warstwie leży błąd.
- Kilka zmian naraz podczas debugowania.
- Szukanie przyczyny, zanim zatrzyma się szkodę.
- Agent triage, który sam zamyka incydenty albo wycisza alerty.
- Optymalizacja klasyfikatora P1 pod precyzję kosztem recall.
- Publikacja postmortemu napisanego przez AI bez weryfikacji faktów.
- Działanie naprawcze „zachować większą ostrożność”.
