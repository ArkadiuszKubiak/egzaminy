# Rozdział ósmy. Optymalizacja kosztu i opóźnień w skali

Ten rozdział odpowiada na pytanie: jak obniżyć koszt i czas odpowiedzi, nie tracąc jakości, której wymaga zadanie, i jak to udowodnić pomiarem. Omówimy wybór modelu, poziom wysiłku, myślenie, koszt przepływów z dużą liczbą narzędzi, równoległe wywołania narzędzi i streaming.

## Część pierwsza. Wykład

### Wybór modelu

Rodzina modeli ma kilka poziomów. Haiku jest najszybszy i najtańszy. Nadaje się do klasyfikacji, routingu, ekstrakcji i zadań subagentów. Sonnet daje mocny kompromis jakości, szybkości i ceny. Opus służy do długiej pracy agentowej przy kodzie i trudnej pracy z wiedzą. Jest domyślnym punktem wyjścia dla złożonych agentów. Fable jest najmocniejszy i najdroższy. Sięgasz po niego dopiero wtedy, gdy ewaluacje przy wyższym wysiłku na Opusie dalej nie wystarczają.

Orientacyjnie, w dolarach za milion tokenów, ceny wyglądają tak. Haiku: dziesięć centów za wejście i pięćdziesiąt centów za wyjście. Sonnet: dwa dolary za wejście i dziesięć za wyjście. Opus: cztery dolary za wejście i dwadzieścia za wyjście. Fable: osiem dolarów za wejście i czterdzieści za wyjście. Ceny trzeba zawsze sprawdzić w aktualnym cenniku. Ważniejsza od liczb jest proporcja: tokeny wyjściowe są około pięć razy droższe od wejściowych.

Model wybierasz na podstawie ewaluacji, a nie nazwy ani pozycji w publicznym rankingu. Zaczynasz od mocnego modelu, budujesz ewaluację na swoim zadaniu, potem testujesz tańsze modele i niższy wysiłek. Zostawiasz najtańszą konfigurację, która dalej przechodzi próg jakości.

Mierzysz koszt udanego zadania, a nie koszt tokena. Koszt udanego zadania to koszt wszystkich tur i ponowień podzielony przez liczbę zadań zakończonych sukcesem. Model o połowę tańszy za token, który potrzebuje trzy razy więcej tur i dwa razy częściej zawodzi, wychodzi drożej.

Modele możesz mieszać. Routing według trudności: mały model klasyfikuje i obsługuje łatwe przypadki, duży obsługuje trudne. Orkiestrator na mocnym modelu, subagenci na tańszych. Eskalacja przy niskiej pewności. Uwaga na pułapkę kaskady. Kaskada zakłada, że mały model wie, kiedy się myli. Jeśli w jakiejś kategorii mały model myli się z wysoką pewnością, jego błędy nigdy nie eskalują. Gdy kategorię znasz z góry, kierujesz ją od razu do większego modelu deterministycznym routingiem, a kaskadę zostawiasz dla reszty.

### Poziom wysiłku

Effort, czyli poziom wysiłku, kontroluje, ile model myśli i jak dokładnie pracuje. Poziomy to niski, średni, wysoki, bardzo wysoki i maksymalny. Wyższy wysiłek oznacza więcej tokenów, więcej czasu i zwykle lepsze wyniki przy trudnych zadaniach. Niższy jest szybszy i tańszy przy prostych.

W Claude Code ustawiasz go poleceniem effort albo model, w ustawieniach albo osobno dla subagenta lub skilla. Niski wysiłek do szybkich edycji, wyszukiwania i rutynowych zmian. Wysoki do trudnego debugowania, architektury i refaktoryzacji wielu plików.

W API to parametr effort. Na nowych modelach jest główną kontrolą głębokości myślenia. Na przykład na Opusie pięć i pięć domyślny wysiłek jest średni, a myślenia nie da się wyłączyć. Pokrętłem jest właśnie wysiłek.

Zasada: wysiłek to pokrętło jakości, kosztu i opóźnienia. Wybierasz najniższy poziom, który przechodzi ewaluacje dla danego typu zadania, i podnosisz go tylko tam, gdzie mierzalnie pomaga. Jeśli siedemdziesiąt procent ruchu to proste wyszukiwania, które przy niskim wysiłku mają identyczną jakość, kierujesz je na niski wysiłek, a złożone pytania na wysoki. Maksymalny wysiłek wszędzie, bo czas programisty jest drogi, to zła odpowiedź. Tak samo pomylenie wysiłku z temperaturą.

### Myślenie

Thinking, czyli myślenie, to rozumowanie modelu przed odpowiedzią. Na obecnych modelach jest adaptacyjne. Model sam decyduje, ile myśleć, a wysiłek to ukierunkowuje. Stary mechanizm stałego budżetu tokenów myślenia jest przestarzały albo odrzucany na nowych modelach.

Rozliczenie: tokeny myślenia są płatne jak tokeny wyjściowe. Dotyczy to także sytuacji, gdy wyświetlanie myślenia jest pominięte albo streszczone. Ustawienie wyświetlania zmienia to, co widzisz, a nie to, ile płacisz. Przekonanie, że ukryte myślenie jest darmowe, to klasyczna pułapka.

Opóźnienie: więcej myślenia oznacza dłuższy czas do pierwszego widocznego tokenu odpowiedzi. Streaming i streszczone myślenie poprawiają odczuwalne opóźnienie.

W pętli z narzędziami bloki myślenia odsyłasz razem z wynikami narzędzi bez zmian. Edytowanie albo usuwanie ich, żeby zaoszczędzić, psuje ciągłość i może skończyć się błędem.

### Koszt przepływów z dużą liczbą narzędzi

Gdzie uciekają pieniądze. Każda tura wysyła cały kontekst: definicje narzędzi, historię i każdy wcześniejszy wynik narzędzia. Duże wyniki narzędzi i wiele tur mnożą tokeny wejściowe. Agent z dwudziestoma pięcioma turami, wynikami narzędzi po dwadzieścia tysięcy tokenów i czterystoma definicjami narzędzi będzie miał ogromny rachunek, nawet jeśli odpowiedzi końcowe są krótkie.

Dźwignie są następujące.

Prompt caching, czyli buforowanie stałego prefiksu: narzędzi, promptu systemowego i wczesnej historii. Prefiks musi być identyczny bajt w bajt. Żadnych znaczników czasu na początku, stała kolejność narzędzi. Odczyt z bufora kosztuje niewielki ułamek ceny wejścia. Kolejność treści ma znaczenie. Jeśli przed sześćdziesięciotysięcznym podręcznikiem wspólnym dla wszystkich stoi imię i rola użytkownika, każdy użytkownik ma inny prefiks i bufor prawie nigdy nie trafia. Wspólna, stabilna treść idzie na początek, z punktem przerwania bufora, a dane zmienne za nim.

Tool search, czyli wyszukiwanie narzędzi z odroczonym ładowaniem. Setki definicji nie są wysyłane w każdej turze, tylko ładowane, gdy są potrzebne.

Przycinanie wyników narzędzi. Tylko potrzebne pola, paginacja, streszczenie. Żadnego zrzucania całych plików albo wielkich obiektów JSON.

Programowe wywoływanie narzędzi. Model pisze kod, który wywołuje narzędzia i filtruje wyniki w piaskownicy. Dane pośrednie w ogóle nie trafiają do kontekstu, trafia tylko wynik.

Edycja kontekstu i kompakcja. Czyszczenie starych wyników narzędzi i streszczanie długiej historii.

Mniej tur. Lepszy projekt narzędzi, czyli jedno narzędzie, które załatwia zadanie, zamiast pięciu gadatliwych. Równoległe wywołania. Jasne instrukcje.

Interfejs wsadowy. Mniej więcej o połowę taniej dla pracy, która nie musi być natychmiast.

Pamiętaj, że samo buforowanie nie załatwi wszystkiego. Odczyt z bufora nie jest darmowy, a duże wyniki narzędzi dalej rosną w historii. Większe okno kontekstu też nie obniża kosztu.

Wszystko mierzysz polem usage na żądanie i na zadanie: tokeny wejściowe, wyjściowe, odczyty i zapisy bufora.

### Równoległe wywołania narzędzi

Model może w jednej odpowiedzi poprosić o kilka niezależnych wywołań narzędzi, czyli zwrócić kilka bloków tool use. Twój kod wykonuje je współbieżnie i odsyła wszystkie wyniki w jednej wiadomości użytkownika, po jednym wyniku na każdy identyfikator wywołania.

Zysk to mniej rund, a więc niższe opóźnienie i mniej ponownego wysyłania kontekstu, czyli niższy koszt.

Pułapki są trzy. Wykonywanie wywołań po kolei marnuje zysk. Odsyłanie wyników w osobnych wiadomościach oducza model równoległości. Scalenie wyników w jeden tekst bez identyfikatorów wywołań jest błędem, bo wyniki muszą być powiązane z wywołaniami. Wywołań zależnych, gdy jedno potrzebuje wyniku drugiego, nie da się zrównoleglić. Jest też opcja wyłączenia równoległości, gdy potrzebna jest ścisła kolejność.

Równoległość zachęcasz krótką instrukcją, żeby niezależne wywołania wykonywać równolegle, i narzędziami, które z założenia są niezależne.

### Streaming wywołań narzędzi

Bez streamingu duże wejście narzędzia, na przykład zawartość pliku albo długi dokument, przychodzi dopiero po całkowitym wygenerowaniu. Interfejs wygląda na zamrożony.

Streaming wysyła zdarzenia w miarę generowania tokenów: przyrosty tekstu i fragmenty wejścia narzędzia w formacie JSON. Opcja eager input streaming na narzędziu sprawia, że wejście jest strumieniowane bez buforowania po stronie serwera.

Obowiązki klienta są trzy. Pokazujesz postęp wcześnie, ale nie uruchamiasz narzędzia, dopóki jego wejście nie jest kompletne. Częściowy JSON parsujesz tolerancyjnie tylko do wyświetlania, a końcowe wejście walidujesz ze schematem. Sprawdzasz powód zakończenia. Jeśli odpowiedź została ucięta przez limit tokenów, wejście narzędzia może być niekompletne, a tolerancyjny parser może po cichu zwrócić niepełny obiekt. Wtedy nie wykonujesz narzędzia, tylko ponawiasz z większym limitem.

Streaming poprawia odczuwalne opóźnienie, czyli czas do pierwszego tokenu i widoczny postęp. Nie zmienia liczby tokenów ani kosztu. Służy też do unikania timeoutów przy długich odpowiedziach. Jeśli użytkownicy anulują i wysyłają ponownie żądanie, bo przez czterdzieści sekund nic nie widzą, streaming rozwiązuje problem, a przy okazji usuwa zdublowany koszt anulowanych żądań.

### Opóźnienie: kolejność dźwigni

Fast mode, czyli tryb szybki, tam gdzie jest dostępny, daje szybsze generowanie z tego samego modelu za wyższą cenę. To szybkość kupiona za pieniądze, a nie za jakość. Do nocnych zadań wsadowych nie ma sensu. Tam lepszy jest interfejs wsadowy.

Dźwignie opóźnienia porządkujesz według ryzyka. Najpierw ustawienia, które nie zmieniają jakości: buforowanie, streaming, sposób wyświetlania myślenia. Potem zmiany pętli i wyjścia: równoległe wywołania, mniej tur, krótsze odpowiedzi. Na końcu kompromisy: niższy wysiłek, mniejszy model, tryb szybki. Każdą zmianę sprawdza ewaluacja. Zaczynanie od mniejszego modelu, gdy problemem jest odczuwalne opóźnienie przy dobrej jakości, to zła kolejność.

Metryki to czas do pierwszego tokenu, łączny czas zadania, koszt udanego zadania, odsetek trafień w bufor i liczba tur na zadanie. Sukces to niższy koszt przy utrzymanej jakości. Rachunek niższy o czterdzieści pięć procent nie jest sukcesem, dopóki nie sprawdzisz, czy zadania dalej się udają.

### Budżety klientów

W platformach sprzedających dostęp do AI z limitem na klienta schemat sprawdź licznik, potem zaktualizuj przepuszcza równoległe żądania, które wszystkie przechodzą sprawdzenie, zanim którekolwiek zaktualizuje licznik. Poprawny schemat to atomowa rezerwacja szacowanego maksymalnego zużycia przed żądaniem i rozliczenie faktycznego zużycia po nim. A żeby uzgodnić zużycie klientów z rachunkiem dostawcy, każdy klient dostaje osobny klucz albo workspace.

## Część druga. Pułapki

Pierwsza pułapka: wybór najtańszego modelu na oko, bez ewaluacji.

Druga pułapka: liczenie ceny za token zamiast kosztu udanego zadania.

Trzecia pułapka: maksymalny wysiłek wszędzie dla jakości.

Czwarta pułapka: przekonanie, że ukryte myślenie jest darmowe, albo stały budżet tokenów myślenia na nowych modelach.

Piąta pułapka: usuwanie bloków myślenia z historii, żeby oszczędzić.

Szósta pułapka: znacznik czasu albo dane użytkownika na początku promptu, przed treścią wspólną, oraz zmienna kolejność narzędzi.

Siódma pułapka: wykonywanie równoległych wywołań po kolei albo odsyłanie wyników w osobnych wiadomościach.

Ósma pułapka: uruchamianie narzędzia na częściowym JSON ze streamingu.

Dziewiąta pułapka: streaming jako sposób na obniżenie rachunku.

Dziesiąta pułapka: tryb szybki do nocnych zadań wsadowych.

Jedenasta pułapka: kaskada modeli w kategorii, w której mały model myli się pewnie.

Jak rozpoznać typ pytania. Który model, koszt i jakość kierują do ewaluacji, kosztu udanego zadania i routingu. Proste kontra trudne zadania i mniej myślenia kierują do wysiłku dobranego do zadania. Koszt myślenia i ukryte rozumowanie kierują do zasady, że myślenie jest płatne jak wyjście i sterowane wysiłkiem. Dużo tur, duże wyniki narzędzi, setki narzędzi kierują do buforowania, wyszukiwania narzędzi, przycinania i programowego wywoływania. Kilka niezależnych wywołań i opóźnienie kierują do współbieżnego wykonania i jednej wiadomości z wynikami. Zamrożony interfejs i anulowania kierują do streamingu.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Kaskada, która nie eskaluje

Ubezpieczyciel przetwarza pięćdziesiąt tysięcy formularzy szkód dziennie. Zbudował kaskadę: mały model wyciąga pola, a tylko wyniki z niską pewnością trafiają do większego modelu. Koszty spadły o sześćdziesiąt procent. Audyty wykazały jednak, że błędy małego modelu na złożonych formularzach komercyjnych nieruchomości były zgłaszane z wysoką pewnością, więc nigdy nie eskalowały. Kategoria formularza jest znana przed ekstrakcją.

Poprawna odpowiedź: formularze komercyjnych nieruchomości od razu do większego modelu, według kategorii, a kaskada dla pozostałych. Oszczędności zostają, a kategoria, w której mały model jest pewny siebie i w błędzie, przestaje od niego zależeć.

### Scenariusz drugi. Bufor, który nie trafia

Asystent zgodności z przepisami wysyła każde żądanie w kolejności: krótki prompt systemowy, imię i rola użytkownika, sześćdziesięciotysięczny podręcznik regulacyjny identyczny dla wszystkich, a na końcu pytanie. Buforowanie jest włączone z punktem przerwania po podręczniku, ale odczyty z bufora są bliskie zera przy ośmiu tysiącach użytkowników dziennie.

Poprawna odpowiedź: prompt systemowy i podręcznik na początek, z punktem przerwania bufora, a imię i rolę użytkownika za niego. Trafienie w bufor wymaga identycznego prefiksu aż do punktu przerwania. Dane użytkownika przed podręcznikiem sprawiały, że każdy miał własny, prawie nigdy nieużywany ponownie bufor.

### Scenariusz trzeci. Czterdzieści sekund ciszy

Narzędzie do badań prawnych generuje notatki średnio po tysiąc pięćset słów, co trwa około czterdziestu sekund. Dwadzieścia pięć procent użytkowników anuluje i wysyła ponownie, zanim notatka się pojawi, co podwaja koszt tych żądań. Długości i jakości notatek nie można zmniejszyć, a wybór modelu jest ustalony.

Poprawna odpowiedź: streaming odpowiedzi, żeby użytkownicy zaczynali czytać po kilku sekundach. Zwróć uwagę, jak treść pytania zamyka inne drogi: długość, jakość i model są zablokowane. Zostaje odczuwalne opóźnienie.

### Scenariusz czwarty. Limity, które przeciekają

Platforma sprzedaje generowanie raportów z miesięcznym limitem tokenów na klienta. Limit sprawdza się przed każdym żądaniem i aktualizuje po nim, ale klienci wysyłający wiele żądań naraz przekraczają limit o dwadzieścia do czterdziestu procent. Do tego finanse nie mogą uzgodnić zużycia klientów z rachunkiem dostawcy, bo wszyscy dzielą jeden klucz API.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza zmiana: atomowa rezerwacja szacowanego maksymalnego zużycia przed żądaniem i rozliczenie faktycznego po nim. Druga zmiana: osobny klucz albo workspace dla każdego klienta i uzgadnianie z raportami zużycia dostawcy według klucza.

## Część czwarta. Powtórka

Model wybierasz ewaluacją na swoim zadaniu. Zaczynasz od mocnego, schodzisz do tańszych i zostawiasz najtańszą konfigurację, która przechodzi próg. Liczysz koszt udanego zadania. Tokeny wyjściowe są około pięć razy droższe od wejściowych. Routing kieruje łatwe przypadki do małego modelu, trudne do dużego.

Wysiłek to pokrętło jakości, kosztu i opóźnienia. Najniższy poziom, który przechodzi ewaluacje, dla każdego typu zadania osobno.

Myślenie jest adaptacyjne i płatne jak wyjście, nawet gdy jest ukryte. Bloki myślenia odsyłasz w pętli narzędzi bez zmian.

Koszt przepływów z narzędziami obniżasz buforowaniem stabilnego prefiksu, wyszukiwaniem narzędzi, przycinaniem wyników, programowym wywoływaniem, edycją kontekstu, mniejszą liczbą tur i wsadami.

Równoległe wywołania wykonujesz współbieżnie i odsyłasz w jednej wiadomości.

Streaming poprawia odczuwalne opóźnienie, a nie koszt. Narzędzia nie uruchamiasz na częściowym wejściu. Dźwignie opóźnienia stosujesz od najmniej ryzykownych, a każdą zmianę sprawdzasz ewaluacją.
