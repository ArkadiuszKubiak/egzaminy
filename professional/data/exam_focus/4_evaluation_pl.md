## 🎯 Moduł 4 — najważniejsze tematy na egzamin

**Domena egzaminu:** Evaluation Engineering and Quality Assurance. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Bramka ewaluacyjna w CI.** Co ją uruchamia (prompt, opisy narzędzi, model, `effort`), na czym blokuje (twarde przypadki krytyczne oraz spadek większy niż szum) i jak ją przyspieszyć (smoke na PR, pełny zbiór nocą, Batches).
2. **Kalibracja sędziego LLM.** Rubryka z kotwicami i odpowiedzią wzorcową, uzasadnienie przed oceną, porównanie z etykietami ludzi (kappa), ponowna kalibracja po zmianie sędziego. Biasy: pozycja, długość, preferencja własnych odpowiedzi.
3. **Szum statystyczny.** Mała różnica na małym zbiorze to nie dowód. Rozwiązania: powtórzenia, przedziały ufności, większy zbiór, próg oparty na zmierzonej wariancji.
4. **Projekt narzędzi pod trafny wybór.** Jednoznaczne nazwy z przestrzenią nazw, opisy „kiedy tak, a kiedy nie”, łączenie nakładających się narzędzi, `strict: true`, błędy z instrukcją naprawy, ewaluacja trafności wyboru.

### Wysokie prawdopodobieństwo

5. **Ewaluacje agentów:** ocena wyniku i ograniczeń zamiast dokładnej trajektorii.
6. **Zbiór ewaluacyjny:** reprezentatywny, z przypadkami brzegowymi i adwersarialnymi, uzupełniany błędami z produkcji, z held-out, bez zanieczyszczenia promptu.
7. **Porównanie parami a ocena punktowa:** wybór wersji a bezwzględna bramka.

### Typowe pułapki

- „Poprośmy model, żeby ocenił, czy jego odpowiedź jest dobra” (autoocena bez kalibracji).
- Skala 1–10 bez kotwic.
- Ten sam przykład w prompcie i w zbiorze testowym.
- Wymaganie identycznej sekwencji wywołań narzędzi od agenta.
- Dwa narzędzia o prawie tym samym opisie („search” i „find”).
- Zmiana sędziego i promptu produktu w tym samym czasie.
