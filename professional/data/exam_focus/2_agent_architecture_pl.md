## 🎯 Moduł 2 — najważniejsze tematy na egzamin

**Domena egzaminu:** Advanced Agent Architecture and Orchestration. Oficjalna waga nie jest znana, ale to najdłuższy kurs w ścieżce (109 min), więc należy spodziewać się wielu pytań. Prawdopodobieństwa to szacunek.

### Bardzo wysokie prawdopodobieństwo

1. **Kiedy subagent, a kiedy nie.** Subagent ma sens przy szerokiej, równoległej i czytającej pracy, którą da się odizolować (np. przeszukanie 40 serwisów, analiza wielu logów). Nie ma sensu przy małych zadaniach i przy sekwencyjnych edycjach tych samych plików. Pamiętaj o koszcie: więcej tokenów i zimny start.
2. **Projekt subagenta.** Konkretny `description` z informacją, *kiedy* go użyć, minimalne narzędzia (recenzent tylko do odczytu), kontrakt wyjścia (format, dowody, ścieżki), samowystarczalny brief.
3. **Zarządzanie kontekstem w długich pętlach.** Rozpoznaj objaw: koszt rośnie z każdą turą, jakość spada po wielu wywołaniach narzędzi. Lekarstwa: przycinanie i paginacja wyników narzędzi, context editing, kompakcja, notatki w plikach, subagenci, tool search. Pamiętaj o wpływie na cache.
4. **Managed Agents a własna pętla.** Kiedy hostowany harness i sandbox, a kiedy Messages API (ZDR, własna infrastruktura, brak platformy). Vault dla sekretów, polityki uprawnień, budżety sesji, wersjonowanie agentów.
5. **Skille.** Opis jest wyzwalaczem, a progressive disclosure sprawia, że wiele skilli kosztuje mało kontekstu. Skill to sposób na zapisanie wiedzy instytucjonalnej. Walidacja: struktura, wyzwalanie, ewaluacje.

### Wysokie prawdopodobieństwo

6. **Mechanika tool use:** wszystkie wyniki równoległych wywołań w jednej wiadomości, `is_error: true` zamiast pomijania, `strict: true`, brak wymuszonego `tool_choice` na najnowszych modelach.
7. **Pluginy i governance:** paczka (skille, komendy, agenci, hooki, MCP), marketplace, ograniczenia przez managed settings, review hooków i serwerów MCP.
8. **Ewolucja architektury na podstawie dowodów:** zaczynaj od prostego (jeden agent albo workflow). Złożoność (subagenci, równoległość) dodaje się dopiero wtedy, gdy trace'y i ewaluacje pokazują wąskie gardło: przepełniony kontekst, czas, specjalizacja.

### Typowe pułapki

- „Dodajmy więcej agentów, będzie lepiej”. Mnoży to tokeny i tryby awarii, a często wystarczy lepszy kontekst albo narzędzie.
- Subagent z pełnymi uprawnieniami do zapisu „na wszelki wypadek”.
- Brief „kontynuuj zadanie” bez kontekstu.
- Opis skilla typu „przydatne narzędzia” nigdy nie wywoła skilla.
- Dynamiczne dane (czas, ID żądania) na początku promptu systemowego rozbijają cache.
- Tworzenie agenta (`agents.create`) przy każdym żądaniu zamiast raz, z wersjonowaniem.
