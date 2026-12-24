# Rozdział drugi. Architektura agentów

To najobszerniejsza dziedzina w kursie Professional, więc spodziewaj się z niej wielu pytań. Zaczniemy od decyzji, czy agent jest w ogóle potrzebny. Potem zobaczysz, jak dzielić pracę między agentów, jak dbać o ich pamięć roboczą i jak przekazywać im wiedzę zespołu.

## Trzy poziomy złożoności

System z modelem możesz zbudować na trzech poziomach. Najprostszy poziom to jedno wywołanie modelu, czyli pytanie i odpowiedź. Na drugim poziomie kod wywołuje model kilka razy w ustalonej kolejności. Taki przepływ nazywa się po angielsku workflow, a kolejnością rządzi w nim twój program. Na trzecim poziomie jest agent. Tam model sam wybiera kolejne kroki i narzędzia, aż uzna, że skończył.

Różnica między tymi poziomami sprowadza się do pytania, kto decyduje o następnym kroku. Jeśli kroki są znane z góry, decyduje kod i wystarczy przepływ. Jeśli drogi nie da się przewidzieć, na przykład przy szukaniu błędu w programie, potrzebujesz agenta.

Zawsze zaczynasz od najprostszego poziomu. Na wyższy przechodzisz dopiero wtedy, gdy pomiar pokazuje konkretny powód. Odpowiedź, która dodaje kolejnych agentów na zapas, żeby system był skalowalny, jest zwykle błędna.

### Przypadek. Autonomiczny agent w szpitalu

Sieć szpitali używa agenta do sprawdzania wypisów. Agent upewnia się, że wypis zawiera leki, alergie, wizyty kontrolne i zalecenia, a potem porównuje dane z dokumentacją medyczną. Przepisy wewnętrzne wymagają tych samych kontroli w tej samej kolejności dla każdego pacjenta. Agent robi je poprawnie, ale za każdym razem w innej kolejności. Do tego sześćdziesiąt procent tokenów zużywa na zastanawianie się, którą kontrolę zrobić następną. Co zmienić w tej architekturze?

### Rozwiązanie

Kroki są znane z góry, więc agent nie ma tu o czym decydować. Kolejnością powinien rządzić kod aplikacji. Wywołuje Claude osobno dla każdej kontroli i sprawdza wynik, zanim przejdzie dalej. Dopisanie kolejności do promptu agenta byłoby tylko prośbą, a dodanie agenta nadzorującego jeszcze podniosłoby koszt.

## Po co są subagenci

Załóżmy, że agent jest naprawdę potrzebny. Pojawia się wtedy następne pytanie: czy ma pracować sam, czy z pomocnikami. Taki pomocnik nazywa się subagentem. To osobny agent, któremu główny agent zleca fragment pracy. Ma własny prompt, własne narzędzia i własny kontekst, czyli własną pamięć roboczą. Pracuje na osobności, a na koniec oddaje krótki wynik.

Z takiego podziału są cztery korzyści. Po pierwsze, główna rozmowa zostaje czysta. Subagent może przeczytać pięćdziesiąt plików, a główny agent zobaczy tylko wniosek. Po drugie, niezależne zadania biegną równolegle i całość trwa krócej. Po trzecie, każdy subagent może się specjalizować, na przykład w recenzowaniu kodu. Po czwarte, proste czytanie można oddać tańszemu modelowi.

Te korzyści mają swoją cenę. Subagent zaczyna bez wiedzy o tym, co już ustalono, więc musi ją zbudować od zera. System z wieloma agentami zużywa kilka razy więcej tokenów niż jeden agent. Pojawiają się też nowe rodzaje błędów, takie jak podwójnie wykonana praca albo szczegół zgubiony w podsumowaniu.

Subagenci pasują więc do pracy szerokiej i niezależnej, takiej jak przeszukanie wielu źródeł. Nie pasują do drobnych zadań, które główny agent zrobi sam w kilku krokach. Nie pasują też do zmian, które mocno od siebie zależą.

### Przypadek. Pięciu subagentów i jeden interfejs

Zespół z branży płatniczej chce zmienić wspólny interfejs i dwanaście miejsc, które z niego korzystają. Planuje uruchomić pięciu subagentów, żeby każdy zmienił część plików. W próbie każdy z nich inaczej wyobraził sobie nowy interfejs. Główny agent długo godził ich zmiany, a kod i tak się nie skompilował. Zespołowi zależy na koszcie. Jak podzielić tę pracę?

### Rozwiązanie

Najlepiej wcale jej nie dzielić. Jeden agent wprowadza zmiany po kolei. Każda poprawka zależy tu od tej samej decyzji, więc musi ją mieć w głowie jeden wykonawca. Przy okazji zużyje kilka razy mniej tokenów.

## Jak przygotować dobrego subagenta

Jeśli praca nadaje się do podziału, trzeba dobrze przygotować wykonawcę. O tym, czy subagent się sprawdzi, decydują cztery rzeczy.

Pierwsza rzecz to opis. Na jego podstawie główny agent decyduje, komu oddać zadanie. Opis musi więc mówić, kiedy użyć tego subagenta. Zdanie „pomocny recenzent” nic nie wyjaśnia, dlatego taki subagent nigdy nie dostanie pracy.

Druga rzecz to narzędzia. Dajesz tylko te, które są konieczne. Recenzent kodu czyta i wyszukuje, ale nie potrzebuje prawa do edycji.

Trzecia rzecz to kształt wyniku. Subagent musi wiedzieć, co ma oddać, jak długi ma być wynik i jakie dowody dołączyć, na przykład nazwę pliku i numer linii.

Czwarta rzecz to samo zlecenie. Subagent nie widzi rozmowy, z której przychodzi zadanie. Zlecenie musi więc zawierać cel, potrzebne informacje, ograniczenia i warunek ukończenia. Polecenie „kontynuuj zadanie” jest bezużyteczne. Druga skrajność, czyli przekazanie całej historii rozmowy, też szkodzi, co za chwilę zobaczysz na przykładzie działu kadr.

Gdzie to wszystko zapisać? W Claude Code, czyli w agencie programistycznym od Anthropic, każdy subagent to plik tekstowy w repozytorium. Na górze pliku są nazwa, opis, narzędzia i model, a pod spodem prompt.

### Przypadek. Subagent, który wie za dużo

Asystent w dziale kadr rozmawia z nowymi pracownikami, a potem zleca subagentowi sprawdzenie ich dokumentów. Jako zlecenie przekazuje całą dotychczasową rozmowę. W siedmiu procentach raportów subagent wpisuje do ryzyk uwagi z negocjacji wynagrodzenia, które z dokumentami nie mają nic wspólnego. Jego prompt już teraz każe oceniać wyłącznie dokumenty. Jak to naprawić?

### Rozwiązanie

Kolejne zdanie w prompcie nie pomoże, bo model ocenia to, co widzi. Trzeba zmienić to, co dostaje. Zlecenie powinno zawierać tylko numery dokumentów, listę kontroli i pola do sprawdzenia. Historia rozmowy w ogóle nie powinna do niego trafić.

## Jak agenci współpracują

Umiesz już przygotować jednego subagenta. Gdy jest ich kilku, trzeba ustalić, kto komu oddaje pracę. Najczęstszy układ to kierownik i wykonawcy. Główny agent, po angielsku orchestrator, planuje pracę, rozdziela ją i łączy wyniki. Odmianą tego układu jest rozgałęzienie, w którym kilku subagentów bada równolegle różne źródła. W potoku praca idzie po kolei, a wynik jednego etapu trafia do następnego. Osobną rolą jest agent sprawdzający, który ocenia pracę innego agenta i nie zna jego toku myślenia.

Niezależnie od układu trzymaj hierarchię płytką. Każdy dodatkowy poziom to kolejne podsumowanie, w którym coś może zginąć.

## Jak działa wywołanie narzędzia

Wszyscy ci agenci działają przez narzędzia. Zobaczmy krok po kroku, co się dzieje, gdy agent chce z któregoś skorzystać. Narzędzie opisujesz nazwą, opisem i schematem danych wejściowych. Gdy Claude chce go użyć, odpowiedź kończy się powodem tool use i zawiera nazwę narzędzia oraz argumenty. Model sam niczego nie uruchamia. Robi to twój kod, a potem odsyła wynik z tym samym identyfikatorem. Claude czyta wynik i decyduje, co dalej. Ta pętla trwa, aż model uzna zadanie za skończone.

Co zrobić, gdy narzędzie zawiedzie? Odsyłasz wynik oznaczony jako błąd i opisujesz, co się stało. Jeśli po cichu pominiesz nieudane wywołanie, model zacznie zgadywać.

Uważaj też na to, jak czytasz argumenty. Zawsze odczytujesz je jako dane w formacie JSON, a nie przez szukanie tekstu. Możesz też włączyć tryb ścisły, po angielsku strict, który gwarantuje, że argumenty pasują do schematu.

Całej tej pętli nie musisz pisać samodzielnie. Oficjalna biblioteka ma do tego gotowy element o nazwie tool runner. Własna pętla przydaje się wtedy, gdy przed wykonaniem narzędzia potrzebujesz zgody człowieka albo chcesz zapisywać własne logi.

A co, jeśli narzędzi są setki? Same ich opisy zajmują wtedy większość kontekstu. Rozwiązaniem jest wyszukiwanie narzędzi, po angielsku tool search. Większość definicji oznaczasz jako ładowane na żądanie, a model odnajduje je dopiero wtedy, gdy są potrzebne.

## Kontekst to budżet

Setki opisów narzędzi to tylko część większego kłopotu, czyli ograniczonego miejsca w kontekście. Kontekst to wszystko, co model widzi w danej chwili: instrukcje, opisy narzędzi, historia rozmowy, wyniki i jego własne myślenie. Wszystko to dzieli jedno okno. Długo pracujący agent zapełnia je szybko, głównie wynikami narzędzi.

Przepełniony kontekst szkodzi, jeszcze zanim skończy się miejsce. Model gubi ważne szczegóły wśród nieważnych. To zjawisko nazywa się po angielsku context rot, czyli psucie się kontekstu. Większe okno go nie leczy, bo przybywa miejsca na śmieci, a nie uwagi.

Jak więc utrzymać porządek? Najpierw pilnujesz, co w ogóle wchodzi: narzędzie zwraca krótki wynik, a gdy coś pominęło, mówi o tym wprost. Potem usuwasz z historii stare wyniki, których nikt już nie potrzebuje. Służy do tego mechanizm o nazwie context editing. Gdy to nie wystarcza, zastępujesz długą historię streszczeniem, co nazywa się kompakcją. Po niej warto przypomnieć modelowi cel zadania, bo streszczenie mogło go rozmyć.

Pozostają ustalenia, które mają przetrwać mimo tego sprzątania. Zapisujesz je poza rozmową, na przykład w pliku z notatkami. Agent wczyta je ponownie, gdy będą potrzebne.

### Przypadek. Migracja, która gubi postęp

Agent przez kilka dni przenosi trzysta raportów do nowego systemu. Dla każdego zakłada jedno zgłoszenie. Praca bywa przerywana, a po wznowieniu agent czyta wcześniejszą rozmowę i na tej podstawie zgaduje, gdzie skończył. Po czterech przerwach jedenaście raportów ma po dwa zgłoszenia, a siedem nie ma żadnego. Co zmienić, żeby wznawianie było pewne?

### Rozwiązanie

Rozmowa nie jest wiarygodnym zapisem postępu. Potrzebny jest zewnętrzny rejestr, na przykład tabela w bazie. Agent odnotowuje w nim każdy raport przed założeniem zgłoszenia i drugi raz po jego założeniu. Po przerwie od razu widać, co jest zrobione, co nietknięte, a co zatrzymało się w połowie. Tylko te ostatnie wpisy trzeba porównać z systemem zgłoszeń.

## Agenci zarządzani

Dotąd zakładaliśmy, że pętlę, kontekst i zapis postępu utrzymuje twój zespół. Tę pracę można też oddać Anthropic. Takie rozwiązanie nazywa się managed agents, czyli agenci zarządzani. Anthropic uruchamia pętlę, a każda sesja dostaje osobny, odizolowany kontener, w którym agent pracuje na plikach i wykonuje polecenia.

Działa to w dwóch krokach. Najpierw raz tworzysz definicję agenta: model, prompt i narzędzia. Definicja ma numer wersji i najlepiej trzymać ją jako plik w repozytorium. Potem przy każdym zadaniu uruchamiasz sesję, która się do tej definicji odwołuje. Częsta zła odpowiedź proponuje tworzenie nowego agenta przy każdym żądaniu.

Agent zarządzany ma kilka wbudowanych zabezpieczeń. Dla każdego narzędzia ustawiasz, czy wolno go używać zawsze, czy najpierw trzeba zapytać, czy ma o tym decydować automatyczna ocena. Ruch sieciowy ograniczasz do listy dozwolonych adresów. Sesji nadajesz budżet, którego nie może przekroczyć. Hasła i klucze trzymasz w sejfie, po angielsku vault. W kontenerze jest tylko znacznik zastępczy, a prawdziwy klucz zostaje podstawiony dopiero wtedy, gdy żądanie wychodzi na zewnątrz. Klucz wpisany do promptu byłby widoczny dla modelu, więc takie odpowiedzi odrzucasz.

Kiedy wybrać agentów zarządzanych? Gdy zadania są długie, zespół mały i nikt nie chce utrzymywać własnej infrastruktury. Taki agent może startować według harmonogramu. Możesz mu też podać kryteria dobrego wyniku, a osobny oceniający będzie odsyłał pracę do poprawy, aż wynik je spełni.

Własną pętlę wybierasz wtedy, gdy obliczenia muszą zostać na twoich serwerach albo gdy przepisy zakazują przechowywania danych u dostawcy.

## Skille, czyli wiedza zespołu

Wiesz już, gdzie agent może działać. Teraz zobaczmy, skąd ma wiedzieć, jak pracuje się w twojej firmie. Każdy zespół ma swoje sposoby: listę kontrolną przed wydaniem, zasady marki, procedurę na wypadek awarii. Taką wiedzę zapisujesz jako skill. To katalog z plikiem instrukcji, do którego możesz dołączyć skrypty i szablony. Może leżeć u jednej osoby albo w repozytorium projektu, a wtedy korzysta z niego cały zespół.

Największą zaletą skilla jest to, że prawie nic nie kosztuje, dopóki nie jest potrzebny. Na początku model widzi tylko jego nazwę i krótki opis. Pełną instrukcję wczytuje dopiero wtedy, gdy zadanie do niej pasuje. Po angielsku nazywa się to progressive disclosure, czyli stopniowe ujawnianie.

Porównaj skill z plikiem CLAUDE, w którym Claude Code trzyma instrukcje projektu. Ten plik jest wczytywany w każdej sesji. Wklejenie do niego długiej procedury, używanej raz w miesiącu, zaśmieca kontekst wszystkim i na co dzień. Procedura powinna być skillem.

O uruchomieniu skilla decyduje jego opis, dokładnie tak jak u subagenta. Skill, który nigdy się nie włącza, ma zwykle opis zbyt ogólny. Kroki, które muszą przebiegać zawsze tak samo, umieść w dołączonym skrypcie, a nie w opisie słownym.

Zanim udostępnisz skill innym, sprawdź go. Przygotuj prośby, które powinny go uruchomić, i takie, które nie powinny. Oceń wyniki na prawdziwych zadaniach i przejrzyj skrypty pod kątem bezpieczeństwa. Po zmianie modelu powtórz te próby.

## Wtyczki, czyli paczka dla całego zespołu

Skill rozwiązuje jeden problem. Gdy chcesz dać dwudziestu osobom cały zestaw, pakujesz go we wtyczkę, po angielsku plugin. Wtyczka do Claude Code może zawierać skille, subagentów, polecenia i połączenia z innymi systemami. Instaluje się ją z firmowego katalogu, po angielsku marketplace, a nowa wersja trafia do wszystkich.

Wtyczka uruchamia kod z uprawnieniami użytkownika, więc nie może być dowolna. Administrator ustala centralnie, z których katalogów wolno instalować, a każda nowa wersja przechodzi przegląd.

## Na koniec rozdziału

Projektując agenta, zadawaj sobie po kolei trzy pytania. Czy w ogóle go potrzebuję, czy wystarczy kod z ustalonymi krokami? Czy jeden wykonawca da sobie radę? I czy widzi on dokładnie to, czego potrzebuje, ani mniej, ani więcej? Agent już działa, więc w następnym rozdziale sprawdzimy, skąd wiadomo, że działa dobrze.
