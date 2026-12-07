## 🎯 Moduł 8 — najważniejsze tematy na egzamin

**Domena egzaminu:** Cost and Latency Optimization at Scale. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Wybór modelu przez ewaluację.** Najtańsza konfiguracja, która przechodzi ewaluację. Metryka to koszt **udanego** zadania, nie cena tokena. Routing: tani model do łatwych przypadków, mocny do trudnych.
2. **`effort`.** Pokrętło jakość / koszt / opóźnienie. Niski do prostych zadań, wysoki do trudnych. Na nowych modelach steruje głębokością myślenia (Opus 5.5: domyślnie `medium`, myślenia nie da się wyłączyć).
3. **Thinking.** Adaptacyjne, płatne jak tokeny wyjściowe, także gdy wyświetlanie jest pominięte. `budget_tokens` jest przestarzały.
4. **Koszt workflow z narzędziami.** Caching stałego prefiksu, `defer_loading` / tool search, przycinanie wyników, programmatic tool calling, compaction, Batches (~50%).
5. **Równoległe wywołania narzędzi.** Wykonanie współbieżne, wszystkie `tool_result` w jednej wiadomości user.

### Wysokie prawdopodobieństwo

6. **Streaming wywołań narzędzi:** `input_json_delta`, `eager_input_streaming`, nie uruchamiaj narzędzia przed kompletnym i zwalidowanym wejściem, sprawdzaj `stop_reason`.
7. **Odczuwalne a rzeczywiste opóźnienie:** streaming poprawia czas do pierwszego tokenu, nie koszt. Fast mode to szybkość kupiona za pieniądze.
8. **Metryki:** `usage` (input, output, cache read/write), odsetek trafień cache, tury na zadanie, koszt udanego zadania.

### Typowe pułapki

- Wybór najtańszego modelu „na oko”, bez ewaluacji.
- Liczenie ceny za token zamiast kosztu udanego zadania.
- Przekonanie, że ukryte myślenie jest darmowe.
- Znacznik czasu na początku system promptu, który psuje cache.
- Wykonywanie równoległych wywołań po kolei albo odsyłanie wyników w osobnych wiadomościach.
- Uruchamianie narzędzia na częściowym JSON ze streamingu.
- `max` effort wszędzie „dla jakości”.
