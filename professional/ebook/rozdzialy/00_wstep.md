# Wstęp. Jak korzystać z tej książki

Ta książka przygotowuje do egzaminu Claude Certified Developer na poziomie Professional. Jest napisana do słuchania: w samochodzie, na spacerze albo przy zmywaniu. Nie ma w niej tabel ani fragmentów kodu, a wszystko, co ważne, pada w pełnych zdaniach.

Egzamin jest po angielsku, a książka po polsku. Dlatego przy ważnym pojęciu usłyszysz raz jego angielską nazwę, a dalej używam już polskiej. Przykład: limit szybkości nazywa się po angielsku rate limit. Gdy zobaczysz tę nazwę w teście, ma ci się od razu przypomnieć polskie wyjaśnienie. Tylko kilka słów, takich jak prompt, hook czy pull request, zostaje po angielsku na stałe, bo tak mówi się o nich także w polskich zespołach.

## Jak wygląda egzamin

Zacznijmy od samego egzaminu. Nie pyta on o podstawy, takie jak to, czym jest token albo jak napisać dobry prompt. Pyta o system, który już działa w produkcji. Taki system obsługuje tysiące żądań dziennie, czasem psuje się o trzeciej w nocy, a jego rachunek potrafi rosnąć szybciej niż ruch.

Pełny test próbny ma siedemdziesiąt pytań i trwa sto dwadzieścia minut. Masz więc około stu sekund na pytanie. Mniej więcej czternaście pytań każe zaznaczyć dwie odpowiedzi, po angielsku select two. Punkt dostajesz tylko wtedy, gdy obie są poprawne. Oficjalny próg zaliczenia nie jest znany, dlatego bezpiecznie jest celować w trzy czwarte poprawnych odpowiedzi.

A jak wygląda pojedyncze pytanie? To krótka historia z konkretnej firmy, na przykład z banku, sklepu albo szpitala. Są w niej liczby, ograniczenia i zwykle opis tego, czego już próbowano. Potem pada pytanie, która zmiana najlepiej rozwiąże problem. Wszystkie odpowiedzi brzmią rozsądnie, a różnica między dobrą a złą bywa niewielka.

## Dwie myśli, które rozstrzygają większość pytań

Skoro odpowiedzi są tak podobne, przyda się coś, co pomoże wybierać. Wystarczą do tego dwie myśli.

Pierwsza myśl brzmi: mechanizm wygrywa z prośbą. Załóżmy, że agentowi nigdy nie wolno usuwać plików. Możesz napisać to w prompcie, ale wtedy tylko prosisz model, żeby się zastosował. Możesz też odebrać mu uprawnienie do usuwania, i wtedy zakaz działa zawsze. Prośba dobrze kształtuje styl i zachowanie. Gdy scenariusz wymaga gwarancji, szukaj odpowiedzi, która pilnuje reguły w kodzie, w konfiguracji albo w uprawnieniach.

Druga myśl brzmi: najpierw pomiar, potem zmiana. Egzamin chętnie podsuwa odpowiedź, która wygląda na zdecydowane działanie, ale zgaduje przyczynę. Ktoś proponuje mocniejszy model, chociaż nikt nie sprawdził, gdzie powstaje błąd. Lepsza odpowiedź najpierw ustala, w którym miejscu leży problem.

Będę się do tych dwóch myśli odwoływać bez ponownego tłumaczenia.

## Plan książki

Zostało powiedzieć, co cię czeka w kolejnych rozdziałach. Egzamin obejmuje osiem dziedzin i każda ma tutaj swój rozdział. Zaczynamy od niezawodnego połączenia z Claude i od budowy agentów. Potem uczymy się patrzeć na działający system i mierzyć jego jakość. Następnie zabezpieczamy agentów i ćwiczymy reagowanie na awarie. Na końcu przechodzimy do pracy wielu agentów w zespole programistów oraz do kosztu i szybkości. Książkę zamyka krótka metoda czytania pytań egzaminacyjnych.

Rozdziały warto słuchać po kolei, bo każde pojęcie tłumaczę tylko raz, tam, gdzie jest najbardziej potrzebne.

W środku rozdziałów usłyszysz przypadki. To historie oparte na pytaniach z banku w aplikacji do nauki. Każdy przypadek kończy się pytaniem. Zatrzymaj wtedy nagranie i spróbuj odpowiedzieć. Potem usłyszysz słowo „rozwiązanie”, a po nim odpowiedź z uzasadnieniem.

Po każdym rozdziale zrób w aplikacji kilka pytań z tej samej dziedziny. Słuchanie buduje zrozumienie, a dopiero pytania pokazują, czy umiesz go użyć pod presją czasu.
