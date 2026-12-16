## 🎯 Moduł 8 — najważniejsze tematy na egzamin

**Domena egzaminu:** Cost and Latency Optimization at Scale. Oficjalna waga nie jest znana. Prawdopodobieństwa to szacunek.

Każdy temat ma ten sam układ: typowy **scenariusz**, **poprawna odpowiedź** z uzasadnieniem, **dlaczego błędne odpowiedzi są błędne** i **jak to rozpoznać**.

---

### Bardzo wysokie prawdopodobieństwo

#### 1. Wybór modelu przez ewaluację

**Scenariusz:** model X jest o połowę tańszy za token niż model Y, ale w zadaniu agentowym potrzebuje 3× więcej tur i dwa razy częściej zawodzi. Który wybrać?

**Poprawna odpowiedź:** decyduje **koszt udanego zadania**, a nie cena tokena:

```
koszt udanego zadania = (koszt wszystkich tur + ponowień) / liczba udanych zadań
```

- zbuduj ewaluację na swoim zadaniu,
- zacznij od mocnego modelu, potem testuj tańsze modele i niższy `effort`,
- zostaw **najtańszą konfigurację, która przechodzi próg jakości**,
- **routing**: mały model (np. Haiku) do łatwych przypadków, mocny do trudnych, eskalacja przy niskiej pewności.

Przykładowe ceny (za milion tokenów wejścia / wyjścia, sprawdź aktualny cennik): Haiku 5.5 $0.10 / $0.50, Sonnet 5.5 $2 / $10, Opus 5.5 $4 / $20, Fable 5.2 $8 / $40. **Tokeny wyjściowe są ok. 5× droższe od wejściowych.**

**Dlaczego błędne odpowiedzi są błędne:**
- **„Zawsze najtańszy model”**: więcej tur i porażek może dać droższe zadanie.
- **„Zawsze najmocniejszy model”**: przepłacanie za łatwe przypadki.
- **„Pozycja w publicznym rankingu”**: rankingi nie mierzą Twojego zadania.

**Jak rozpoznać:** „który model”, „koszt i jakość” → ewaluacja + koszt udanego zadania + routing.

---

#### 2. `effort`

**Scenariusz:** w Claude Code programista głównie robi drobne zmiany nazw, ale czasem debuguje trudny wyścig wątków.

**Poprawna odpowiedź:** `effort` (`low`, `medium`, `high`, `xhigh`, `max`) to pokrętło **jakość / koszt / opóźnienie**:
- niski przy rutynowych edycjach i wyszukiwaniu (szybciej, taniej),
- wysoki przy trudnym debugowaniu, architekturze i refaktoryzacji wielu plików,
- w Claude Code przez `/effort`, `/model`, ustawienia albo per subagent,
- w API parametr `effort`. Na nowych modelach to główna kontrola głębokości myślenia (Opus 5.5: domyślnie `medium`, myślenia nie da się wyłączyć).

*Zasada:* najniższy poziom, który przechodzi ewaluacje dla danego typu zadania.

**Dlaczego błędne odpowiedzi są błędne:**
- **„`max` zawsze, bo czas programisty jest droższy”**: wolniej i drożej przy prostych zadaniach.
- **„`effort` to temperatura”**: to inny parametr.
- **„Na Opus 5.5 wyłącz myślenie przez `thinking: disabled`”**: nieobsługiwane, pokrętłem jest `effort`.

**Jak rozpoznać:** „proste vs trudne zadania”, „mniej myślenia” → `effort` dobrany do zadania.

---

#### 3. Thinking i jego koszt

**Scenariusz:** aplikacja ukrywa myślenie przed użytkownikami (`display: "omitted"`), a zespół zakłada, że to obniży rachunek.

**Poprawna odpowiedź:**
- myślenie jest **adaptacyjne** (`thinking: {type: "adaptive"}`): model sam decyduje, ile myśleć, a `effort` to ukierunkowuje,
- tokeny myślenia są płatne jak **tokeny wyjściowe**, także gdy wyświetlanie jest pominięte lub streszczone. Ustawienie wyświetlania zmienia to, co widzisz, a nie to, ile płacisz,
- więcej myślenia = dłuższy czas do pierwszego tokenu odpowiedzi,
- w pętli z narzędziami bloki myślenia odsyła się **bez zmian**.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Ukryte myślenie jest darmowe”**: fałsz.
- **„Ustaw `budget_tokens: 1024`”**: przestarzałe albo odrzucane na nowych modelach.
- **„Usuń bloki myślenia z historii, żeby oszczędzić”**: psuje ciągłość i może skończyć się błędem.

**Jak rozpoznać:** „koszt myślenia”, „ukryte rozumowanie” → płatne jak output, sterowane przez `effort`.

---

#### 4. Koszt workflow z dużą liczbą narzędzi

**Scenariusz:** agent wykonuje 25 tur na zadanie, każde narzędzie zwraca ok. 20K tokenów, a do tego ma 400 definicji narzędzi. Odpowiedzi końcowe są krótkie, a rachunek ogromny.

**Poprawna odpowiedź:** każda tura wysyła **cały kontekst** (definicje + historia + wszystkie wyniki), więc koszt rośnie z każdą turą. Dźwignie:

| Dźwignia | Co daje |
|---|---|
| **prompt caching** stałego prefiksu | odczyt z cache to ułamek ceny wejścia. Prefiks bajt w bajt identyczny: bez znaczników czasu, stała kolejność narzędzi |
| **tool search** (`defer_loading: true`) | definicje ładowane, gdy są potrzebne, a nie 400 w każdej turze |
| **przycinanie wyników** | tylko potrzebne pola, paginacja, streszczenie |
| **programmatic tool calling** | model pisze kod, który wywołuje narzędzia i filtruje dane w sandboxie, a do kontekstu trafia tylko wynik |
| **context editing / compaction** | czyszczenie starych wyników, streszczenie historii |
| **mniej tur** | jedno narzędzie na poziomie zadania zamiast pięciu „gadatliwych”, równoległe wywołania |
| **Batches API** | ok. 50% taniej dla pracy, która nie musi być natychmiast |

**Dlaczego błędne odpowiedzi są błędne:**
- **„Większe okno kontekstu”**: nie obniża kosztu.
- **„Caching sam załatwi wszystko”**: odczyt z cache nie jest darmowy, a duże wyniki dalej rosną w historii.
- **„Znacznik czasu na początku system promptu”**: psuje cache przy każdym żądaniu.

**Jak rozpoznać:** „dużo tur”, „duże wyniki narzędzi”, „setki narzędzi” → caching, tool search, przycinanie, programmatic tool calling.

---

#### 5. Równoległe wywołania narzędzi

**Scenariusz:** model zwrócił trzy niezależne bloki `tool_use` w jednej odpowiedzi. Jak odesłać wyniki?

**Poprawna odpowiedź:** wykonaj je **współbieżnie** i odeślij **wszystkie wyniki w jednej wiadomości user**:

```python
results = await asyncio.gather(*(run_tool(b) for b in tool_use_blocks))
messages.append({"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": b.id, "content": r}
    for b, r in zip(tool_use_blocks, results)
]})
```

- zysk: mniej rund = niższe opóźnienie i mniej ponownego wysyłania kontekstu,
- **zależnych wywołań** (B potrzebuje wyniku A) nie da się zrównoleglić,
- `disable_parallel_tool_use` wyłącza równoległość, gdy potrzebna jest ścisła kolejność.

**Dlaczego błędne odpowiedzi są błędne:**
- **„Wykonaj po kolei, każdy wynik w osobnej wiadomości”**: traci zysk i **oducza model równoległości**.
- **„Scal wyniki w jeden tekst bez `tool_use_id`”**: wyniki muszą być powiązane z wywołaniami.

**Jak rozpoznać:** „kilka niezależnych wywołań”, „opóźnienie” → współbieżnie + jedna wiadomość.

---

### Wysokie prawdopodobieństwo

#### 6. Streaming wywołań narzędzi

**Scenariusz:** Claude zapisuje plik 3 000 linii narzędziem `write_file`, a użytkownik długo widzi „zamrożony” spinner.

**Poprawna odpowiedź:** streaming z **`eager_input_streaming: true`** na narzędziu. Fragmenty wejścia (`input_json_delta`) przychodzą na bieżąco, więc UI pokazuje postęp. Ale:
- **nie uruchamiaj narzędzia na częściowym JSON**: tylko do wyświetlania,
- po zakończeniu bloku **zwaliduj wejście ze schematem**,
- sprawdź **`stop_reason`**: przy `max_tokens` wejście może być ucięte, a tolerancyjny parser może „po cichu” zwrócić niekompletny obiekt. Wtedy nie wykonuj, tylko ponów z większym limitem.

**Pułapka:** wykonanie narzędzia na pierwszym fragmencie, który „parsuje się”.

#### 7. Odczuwalne a rzeczywiste opóźnienie

**Scenariusz:** użytkownicy czekają 10+ s na pierwszy znak, bo model myśli. Jakość odpowiedzi jest dobra.

**Poprawna odpowiedź:** **streaming** i streszczone myślenie lub wskaźnik postępu poprawiają **odczuwalne** opóźnienie bez zmiany jakości. Streaming **nie zmienia kosztu** ani liczby tokenów. **Fast mode** to ten sam model z szybszym generowaniem za wyższą cenę (szybkość kupiona za pieniądze, nie za jakość).

**Kolejność dźwigni opóźnienia według ryzyka:** ustawienia (caching, streaming, wyświetlanie myślenia) → zmiany pętli (równoległość, mniej tur, krótsze odpowiedzi) → kompromisy (niższy `effort`, mniejszy model, fast mode). Każdą zmianę sprawdza ewaluacja.

**Pułapka:** „włączmy streaming, żeby obniżyć rachunek” albo zaczynanie od mniejszego modelu.

#### 8. Metryki

**Scenariusz:** jak zmierzyć, czy optymalizacja się udała?

**Poprawna odpowiedź:** pole **`usage`** per żądanie (`input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`), agregowane per zadanie: **koszt udanego zadania**, odsetek trafień cache, tury na zadanie, czas do pierwszego tokenu, czas całego zadania. Sukces = niższy koszt **przy utrzymanej jakości** (ewaluacja).

**Pułapka:** „rachunek spadł o 45%, więc sukces”, bez sprawdzenia skuteczności.

---

### Typowe pułapki

- Wybór najtańszego modelu „na oko”, bez ewaluacji.
- Liczenie ceny za token zamiast kosztu udanego zadania.
- Przekonanie, że ukryte myślenie jest darmowe.
- Znacznik czasu na początku system promptu albo zmienna kolejność narzędzi, które psują cache.
- Wykonywanie równoległych wywołań po kolei albo odsyłanie wyników w osobnych wiadomościach.
- Uruchamianie narzędzia na częściowym JSON ze streamingu.
- `max` effort wszędzie „dla jakości”.
- Fast mode do nocnych zadań wsadowych (zamiast Batches).
