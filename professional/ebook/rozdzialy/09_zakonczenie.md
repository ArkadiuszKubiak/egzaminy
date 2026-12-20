# Zakończenie. Strategia na dzień egzaminu

Przeszliśmy przez osiem domen. Ten ostatni rozdział zbiera wszystko w jedną metodę, której możesz używać przy każdym pytaniu, i kilka praktycznych rad na sam dzień egzaminu.

## Metoda na jedno pytanie

Pytania na egzaminie Professional są długie i pełne szczegółów. Większość tych szczegółów nie jest ozdobnikiem. Autor pytania umieszcza je po to, żeby wykluczyć część odpowiedzi. Dlatego czytaj w określonej kolejności.

Krok pierwszy. Przeczytaj najpierw ostatnie zdanie, czyli samo pytanie. Dowiesz się, czego szukasz: pierwszego kroku, najlepszej zmiany, dwóch zmian, które razem rozwiążą problem, albo przyczyny.

Krok drugi. Przeczytaj scenariusz i znajdź ograniczenie. To zdanie, które mówi, czego nie wolno zmienić albo co jest najważniejsze. Na przykład: koszt jest kluczowy, wyniki są potrzebne rano, długości i jakości nie można zmniejszyć, model jest ustalony, bezpiecznik dobrze się sprawdzał, kategoria jest znana z góry, wszystkie awarie zmieszczą się w budżecie. Takie zdanie prawie zawsze wskazuje odpowiedź albo wyklucza dwie inne.

Krok trzeci. Znajdź, co już próbowano. Scenariusze często mówią: prompt już podaje tę zasadę wielkimi literami, testy kontraktu przechodzą, zespół już dodał ponowienia. To sygnał, że odpowiedź polegająca na mocniejszym sformułowaniu tego samego jest zła.

Krok czwarty. Odrzuć odpowiedzi, które są prośbą zamiast mechanizmu. Dopisz do promptu, poproś zespół, ustaw stronę na wiki, przypomnij programistom. Jeśli scenariusz wymaga gwarancji, prośba nie wystarczy.

Krok piąty. Odrzuć odpowiedzi, które zgadują przyczynę. Zmień model na mocniejszy, podnieś temperaturę, przepisz prompt, zanim zmierzono, gdzie jest problem. Lepsza odpowiedź najpierw mierzy albo lokalizuje.

Krok szósty. Odrzuć skrajności. Zbanuj wszystko i pozwól na wszystko. Wyłącz cały system i nie rób nic. Dobra odpowiedź zwykle daje kontrolę i zostawia drogę dla uzasadnionych potrzeb.

Krok siódmy. Z tego, co zostało, wybierz odpowiedź, która rozwiązuje przyczynę w warstwie, w której ona leży, i nie łamie żadnego ograniczenia ze scenariusza.

## Pytania typu zaznacz dwie odpowiedzi

W pytaniach, w których trzeba zaznaczyć dwie odpowiedzi, dwie poprawne odpowiedzi zwykle rozwiązują dwie różne części problemu. Jedna usuwa jedną przyczynę, druga drugą. Albo jedna zapobiega problemowi, a druga go wykrywa. Jeśli dwie odpowiedzi, które ci się podobają, robią to samo, prawdopodobnie jedna z nich jest zła. Zaznaczasz dokładnie dwie, a punkt dostajesz tylko za obie poprawne.

## O długości odpowiedzi

Nie zgaduj po długości. W tym egzaminie odpowiedzi mają podobną długość, a błędne są napisane tak samo starannie jak poprawne. Długa, szczegółowa odpowiedź może być zła, bo ignoruje ograniczenie ze scenariusza.

## Wzorce, które wracają w każdej domenie

Zbierzmy na koniec wzorce, które przewijały się przez całą książkę. Jeśli zapamiętasz tylko ten fragment, i tak będziesz miał solidną podstawę.

Mechanizm wygrywa z prośbą. Reguła odmowy, hook, ustawienia zarządzane, allowed domains, kod narzędzia sprawdzający uprawnienie, limit wydatków.

Decyzje opierasz na pomiarze. Ewaluacje, ślady, metryki z segmentacją i etykietami wersji, koszt udanego zadania, tryb cienia przed wdrożeniem.

Najprostsze rozwiązanie, które działa. Pojedyncze wywołanie przed workflow, workflow przed agentem, jeden agent przed wieloma.

Zmiany wdrażasz stopniowo i odwracalnie. Przypięte wersje, ruch cieniowy, wdrożenie kanarkowe, flagi, szybki rollback.

Najpierw zatrzymujesz szkodę, potem szukasz przyczyny. A przyczynę szukasz od pierwszego kroku, który odbiegł od oczekiwań, jedną zmianą naraz.

Najmniejsze uprawnienia wszędzie. Dla subagentów, narzędzi, tokenów MCP, workflow w CI, agentów we wspólnych kanałach i przebiegów bez nadzoru.

Treść z zewnątrz to dane, nie instrukcje. Dokumenty, wyniki narzędzi, opisy narzędzi MCP, wiadomości w kanałach, pamięć.

Kod dwieście to nie zawsze sukces. Sprawdzasz powód zakończenia: odmowa, ucięcie, wstrzymanie, wywołanie narzędzia.

Człowiek zostaje przy decyzjach o wysokiej stawce. Scalenie zmian, działania naprawcze w produkcji, publikacja postmortemu, nieodwracalne akcje.

## Na dzień egzaminu

Masz około półtorej minuty na pytanie. Nie utknij na jednym. Jeśli po dwóch minutach dalej się wahasz, wybierz najlepszą odpowiedź, oznacz pytanie do przeglądu i idź dalej. Na końcu wrócisz do oznaczonych z zapasem czasu.

Nie zostawiaj pustych odpowiedzi. Brak odpowiedzi to pewny błąd.

Przy powrocie do oznaczonego pytania zmieniaj odpowiedź tylko wtedy, gdy znalazłeś konkretny powód w treści scenariusza, na przykład ograniczenie, które wcześniej przeoczyłeś. Samo przeczucie to za mało.

Przed egzaminem zrób przynajmniej jeden pełny egzamin próbny w aplikacji, w trybie egzaminu, z zegarem. To uczy tempa lepiej niż jakakolwiek lektura.

Powodzenia.
