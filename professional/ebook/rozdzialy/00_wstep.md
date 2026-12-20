# Wstęp. Jak korzystać z tej książki

Ta książka przygotowuje do egzaminu Claude Certified Developer, poziom Professional, w skrócie CCDV-P. Została napisana tak, żeby dało się jej słuchać, na przykład w samochodzie, na spacerze albo przed snem. Dlatego nie ma w niej tabel, fragmentów kodu ani skrótów, które lektor musiałby literować. Wszystko, co ważne, jest powiedziane pełnymi zdaniami.

Egzamin jest po angielsku, a ta książka jest po polsku. Kluczowe terminy zostawiam jednak w oryginale i od razu je tłumaczę. Na przykład: prompt caching, czyli buforowanie promptu. Albo: rate limit, czyli limit szybkości. Dzięki temu na egzaminie rozpoznasz te słowa od razu, bez tłumaczenia w głowie.

## Jak wygląda egzamin

Egzamin Professional sprawdza, czy umiesz budować i utrzymywać systemy z Claude w produkcji. Nie chodzi już o podstawy, takie jak to, czym jest token albo jak napisać dobry prompt. Chodzi o to, co się dzieje, kiedy system obsługuje tysiące żądań dziennie, kiedy coś się psuje o trzeciej w nocy, kiedy rachunek rośnie szybciej niż ruch, i kiedy dwudziestu programistów używa agentów w tym samym repozytorium.

Pełny test próbny, zgodny z przewodnikiem egzaminacyjnym w wersji pierwszej, ma siedemdziesiąt pytań i sto dwadzieścia minut. Daje to mniej więcej półtorej minuty na pytanie, z niewielkim zapasem. Około czternastu pytań to pytania typu select two, czyli zaznacz dwie odpowiedzi. Takie pytanie daje punkt tylko wtedy, gdy obie zaznaczone odpowiedzi są poprawne. Oficjalny próg zaliczenia nie jest znany. Bezpiecznie jest celować w co najmniej trzy czwarte poprawnych odpowiedzi.

Pytania są długie. Każde to scenariusz z konkretnej firmy: bank, ubezpieczyciel, sklep internetowy, zespół platformowy. W scenariuszu są liczby, ograniczenia i zwykle opis tego, co już próbowano i co nie zadziałało. Potem pada pytanie: która zmiana najlepiej rozwiąże problem. Cztery odpowiedzi brzmią rozsądnie. Różnica między dobrą a złą odpowiedzią jest często subtelna.

## Osiem domen egzaminu

Egzamin obejmuje osiem obszarów. Każdemu odpowiada jeden rozdział tej książki.

Pierwszy obszar to integracja produkcyjna, niezawodność i ugruntowanie wiedzy. Mówimy tam o wyszukiwaniu w sieci z zaufanych źródeł, o wdrażaniu przez potoki CI CD, o ponawianiu błędów i o migracji na nowe modele.

Drugi obszar to zaawansowana architektura agentów i orkiestracja. Kiedy jeden agent wystarczy, a kiedy potrzeba wielu. Jak dzielić pracę między agentów, jak zarządzać kontekstem w długich zadaniach i jak działają agenci zarządzani przez Anthropic.

Trzeci obszar to obserwowalność i monitoring produkcyjny. Co logować, jak śledzić przebieg żądania krok po kroku, jakie metryki obserwować i jak rozpoznać, że jakość po cichu spada.

Czwarty obszar to inżynieria ewaluacji i zapewnianie jakości. Jak budować zestawy testowe, jak oceniać odpowiedzi automatycznie, jak używać modelu jako sędziego i jak blokować wdrożenie, które pogarsza wyniki.

Piąty obszar to zabezpieczenia w czasie działania i bezpieczeństwo produkcyjne. Wstrzykiwanie poleceń, uprawnienia narzędzi, piaskownice, sekrety i zasada najmniejszych uprawnień.

Szósty obszar to zaawansowane debugowanie i reagowanie na incydenty. Jak czytać ślady działania agenta, jak znaleźć prawdziwą przyczynę błędu i jak przeprowadzić incydent od wykrycia do wniosków.

Siódmy obszar to operacje na flocie agentów w dostarczaniu oprogramowania. Claude Code w zespołach, ustawienia zarządzane centralnie, hooki, serwery MCP, agenci w CI i zasady pracy wielu sesji naraz.

Ósmy obszar to optymalizacja kosztu i opóźnień w skali. Wybór modelu, poziom wysiłku, buforowanie promptu, przetwarzanie wsadowe i streaming.

## Jak zbudowany jest każdy rozdział

Każdy rozdział ma cztery części. Najpierw wykład, czyli spokojne omówienie materiału. Potem pułapki, czyli typowe złe odpowiedzi, które egzamin podsuwa, i sposób, żeby je rozpoznać. Następnie scenariusze. To historie oparte na pytaniach z banku, opowiedziane tak, jak opowiada się przypadek na szkoleniu: sytuacja, co poszło źle, jaka decyzja jest właściwa i dlaczego. Na końcu powtórka, czyli kilka zdań do zapamiętania.

Najlepiej słuchać jednego rozdziału na raz, a potem od razu zrobić kilka pytań z tej samej domeny w aplikacji do nauki. Słuchanie buduje zrozumienie, a pytania sprawdzają, czy umiesz je zastosować pod presją.

## Jedna zasada, która wraca w całej książce

Zanim zaczniemy, zapamiętaj jedną myśl, bo będzie wracać w prawie każdym rozdziale. Na tym egzaminie mechanizm wygrywa z prośbą. Jeśli coś musi być zawsze prawdą, na przykład agent nie może usuwać plików, odpowiedź musi bazować na wyszukiwaniu tylko z zaufanych stron albo wydatki nie mogą przekroczyć budżetu, to poprawna odpowiedź prawie zawsze egzekwuje to w kodzie, w konfiguracji albo w uprawnieniach. Zła odpowiedź prosi o to model w prompcie albo prosi ludzi, żeby pamiętali. Prośba jest dobra do kształtowania stylu i zachowania. Do gwarancji potrzebny jest mechanizm.

Druga myśl brzmi tak: decyzje opieraj na pomiarze. Zanim zmienisz model, prompt albo architekturę, sprawdź, gdzie naprawdę leży problem. Egzamin często podsuwa odpowiedź, która wygląda na zdecydowane działanie, ale zgaduje przyczynę. Lepsza odpowiedź najpierw mierzy.

Zaczynamy.
