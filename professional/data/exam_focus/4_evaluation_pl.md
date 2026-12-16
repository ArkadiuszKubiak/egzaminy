## 🎯 Moduł 4 — najważniejsze tematy na egzamin

**Domena egzaminu:** Evaluation Engineering and Quality Assurance. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Bramka ewaluacyjna w CI

**Scenariusz:** pełny zbiór ewaluacyjny (2 000 przypadków) trwa 3 godziny, więc programiści go pomijają, a regresje trafiają do produkcji.

**Poprawna odpowiedź:** ewaluacje warstwowo, każda w swoim miejscu:

| Kiedy | Co | Cel |
|---|---|---|
| Każdy PR zmieniający prompt, opisy narzędzi, model, `effort` | **smoke** (np. 50–100 przypadków) + twarde przypadki krytyczne | szybka informacja, blokada oczywistych regresji |
| Nocą / przed wydaniem | **pełny zbiór**, np. przez Batches (taniej) | dokładny pomiar |

- **Co blokuje:** porażka twardego przypadku krytycznego (bezpieczeństwo, zgodność) **albo** spadek większy niż zmierzony szum.
- **Co uruchamia:** zmiana w ścieżkach z promptami, narzędziami i konfiguracją modelu.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Pełny zbiór przy każdym commicie”**: za wolno i za drogo, więc ludzie go obchodzą.
- **„Usuńmy ewaluacje z CI, będziemy testować ręcznie”**: brak kontroli.
- **„Blokuj przy każdym spadku o 0,1 pkt”**: szum powoduje fałszywe blokady.

**Jak rozpoznać:** „za wolne”, „pomijają” → warstwy (smoke + pełny nocą). „Fałszywe alarmy” → próg oparty na szumie.

---

#### 2. Kalibracja sędziego LLM

**Scenariusz:** sędzia LLM ocenia odpowiedzi w skali 1–10, a wyniki nie zgadzają się z oceną ekspertów.

**Poprawna odpowiedź:**
- **rubryka z kotwicami**: co konkretnie oznacza każda ocena (np. „2 = jedna błędna informacja faktograficzna”),
- **odpowiedź wzorcowa** do porównania,
- **uzasadnienie przed oceną** (model najpierw analizuje, potem ocenia),
- **porównanie z etykietami ludzi** (zgodność, np. kappa) na próbce,
- **ponowna kalibracja** po każdej zmianie modelu-sędziego.

**Znane biasy sędziego:** pozycja (preferuje pierwszą odpowiedź, więc zamieniaj kolejność), długość (preferuje dłuższe), preferencja własnych odpowiedzi.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Skala 1–10 bez opisu”**: każdy (i model) rozumie ją inaczej.
- **„Ten sam model ocenia własne odpowiedzi bez kalibracji”**: autoocena jest stronnicza.
- **„Wyższa temperatura sędziego dla różnorodności”**: większy szum.

**Jak rozpoznać:** „sędzia niezgodny z ekspertami” → rubryka, kotwice, kalibracja z ludźmi.

---

#### 3. Szum statystyczny

**Scenariusz:** nowy prompt dał 83% zamiast 81% na zbiorze 50 przypadków. Zespół chce go wdrożyć jako „lepszy”.

**Poprawna odpowiedź:** 2 pkt na 50 przypadkach to jeden przypadek, czyli prawdopodobnie szum. Przed decyzją:
- **powtórzenia** (kilka przebiegów) i zmierzona wariancja,
- **przedziały ufności**,
- **większy zbiór**,
- **próg decyzji** większy niż zmierzony szum.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Każda poprawa się liczy”**: bez sprawdzenia szumu to loteria.
- **„Temperatura 0 usuwa szum”**: zmniejsza go, ale nie usuwa, a zbiór dalej jest za mały.

**Jak rozpoznać:** „mała różnica”, „mały zbiór”, „wyniki się wahają” → powtórzenia, przedziały ufności, większy zbiór.

---

#### 4. Narzędzia, które model wybiera trafnie

**Scenariusz:** agent ma narzędzia `search` i `find`. Często wybiera złe albo przekazuje błędne parametry.

**Poprawna odpowiedź:**

```json
{
  "name": "crm_search_customers",
  "description": "Search customers by email or name. Use for questions about a specific customer. Do NOT use for orders (use orders_search).",
  "strict": true,
  "input_schema": {"type": "object", "properties": {
      "query": {"type": "string", "description": "Email or full name"}},
    "required": ["query"]}
}
```

- **jednoznaczne nazwy z przestrzenią nazw** (`crm_…`, `orders_…`),
- **opis „kiedy tak, a kiedy nie”**,
- **łączenie nakładających się narzędzi** w jedno,
- **`strict: true`** dla poprawnych parametrów,
- **błędy z instrukcją naprawy** („no customer found; try the full email”),
- **ewaluacja trafności wyboru narzędzi** (czy model wybrał właściwe na zestawie pytań).

**Dlaczego błędne odpowiedzi są błędne:**
- **„Dopisz w prompcie, żeby uważał przy wyborze”**: nie usuwa niejednoznaczności.
- **„Większy model”**: drożej, a problem projektowy zostaje.

**Jak rozpoznać:** „wybiera złe narzędzie”, „podobne narzędzia” → nazwy, opisy, łączenie, ewaluacja wyboru.

---

### Wysokie prawdopodobieństwo

#### 5. Ewaluacje agentów

**Scenariusz:** test agenta wymaga dokładnej sekwencji: `search` → `read` → `write`. Agent, który robi `read` → `search` → `write` z poprawnym wynikiem, oblewa test.

**Poprawna odpowiedź:** oceniaj **wynik końcowy i ograniczenia** (czy zadanie wykonane, czy nie było zakazanych akcji, koszt i tury w limicie), a nie dokładną trajektorię.

**Pułapka:** wymaganie identycznej sekwencji wywołań. Kruche i karze poprawne rozwiązania.

#### 6. Dobry zbiór ewaluacyjny

**Scenariusz:** zbiór zawiera tylko „ładne” przykłady z dokumentacji i wszystko przechodzi, a w produkcji są błędy.

**Poprawna odpowiedź:** zbiór reprezentatywny dla ruchu produkcyjnego, z przypadkami brzegowymi i adwersarialnymi, uzupełniany błędami z produkcji, z częścią held-out. Przykłady z promptu (few-shot) **nie mogą** być w zbiorze testowym (zanieczyszczenie).

**Pułapka:** ten sam przykład w prompcie i w zbiorze testowym.

#### 7. Porównanie parami a ocena punktowa

**Scenariusz:** zespół wybiera między dwiema wersjami promptu, a osobno potrzebuje bramki „jakość ≥ 4/5”.

**Poprawna odpowiedź:** **porównanie parami** (A vs B, z zamianą kolejności) do wyboru wersji, bo jest czulsze na różnice. **Ocena punktowa z rubryką** do bezwzględnej bramki.

**Pułapka:** zmiana sędziego i promptu produktu jednocześnie. Nie wiesz, co spowodowało zmianę wyniku.

---

### Typowe pułapki

- „Poprośmy model, żeby ocenił, czy jego odpowiedź jest dobra” (autoocena bez kalibracji).
- Skala 1–10 bez kotwic.
- Wnioski z 2 pkt różnicy na 50 przypadkach.
- Ten sam przykład w prompcie i w zbiorze testowym.
- Wymaganie identycznej sekwencji wywołań narzędzi od agenta.
- Dwa narzędzia o prawie tym samym opisie („search” i „find”).
- Zmiana sędziego i promptu produktu w tym samym czasie.
