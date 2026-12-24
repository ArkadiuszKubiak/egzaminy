# Rozdział ósmy. Koszt i szybkość

System działa dobrze, ale jest za drogi albo za wolny. W tym rozdziale poznasz sposoby, żeby to poprawić bez psucia jakości. Każdą zmianę z tego rozdziału sprawdzasz ewaluacją i kosztem ukończonego zadania, więc nie będę tego powtarzać przy każdym temacie.

## Wybór modelu

Zaczniemy od decyzji, która najmocniej wpływa na rachunek, czyli od wyboru modelu. Modele Claude tworzą cztery poziomy. Haiku jest najszybszy i najtańszy, dobry do sortowania i wyciągania danych. Sonnet łączy dobrą jakość z rozsądną ceną. Opus radzi sobie z długą pracą agentów i trudnym kodem. Fable jest najmocniejszy i najdroższy, więc sięgasz po niego dopiero wtedy, gdy Opus nie wystarcza mimo wyższego poziomu wysiłku.

Różnice w cenie są duże. Milion tokenów wejściowych w modelu Haiku kosztuje około dziesięciu centów, w modelu Sonnet dwa dolary, w modelu Opus cztery, a w modelu Fable osiem. Przed decyzją sprawdź aktualny cennik. Ważniejsza jest zasada, która się nie zmienia: tokeny wyjściowe są mniej więcej pięć razy droższe od wejściowych.

Jak wybrać? Zacznij od mocnego modelu i zmierz jakość na swoim zadaniu. Potem próbuj tańszych i zatrzymaj się na najtańszym, który nadal przechodzi próg. Miejsce w publicznym rankingu nie mówi, jak model poradzi sobie z twoimi danymi. Uważaj też na pozorną oszczędność. Model o połowę tańszy, który potrzebuje trzy razy więcej kroków, w sumie kosztuje więcej.

## Łatwe zadania tanio, trudne drożej

Wybór nie musi być jeden dla całego systemu. Zadania możesz kierować do modeli według trudności, co po angielsku nazywa się routing. Prostym pytaniem zajmuje się mały model, a trudnym duży.

Odmianą tego pomysłu jest kaskada. Mały model próbuje zawsze pierwszy, a dopiero gdy nie jest pewny wyniku, zadanie przechodzi do większego. Kaskada ma jednak słaby punkt. Działa tylko wtedy, gdy mały model wie, że się myli.

### Przypadek. Kaskada, która nie prosi o pomoc

Ubezpieczyciel przetwarza pięćdziesiąt tysięcy formularzy dziennie. Mały model wyciąga dane, a niepewne wyniki trafiają do dużego. Koszty spadły o sześćdziesiąt procent. Kontrola wykazała jednak, że w formularzach dotyczących nieruchomości firmowych mały model często się myli i jest przy tym bardzo pewny siebie. Takie błędy nigdy nie trafiały wyżej. Rodzaj formularza jest znany, zanim zacznie się przetwarzanie. Co zmienić?

### Rozwiązanie

Formularze nieruchomości firmowych trzeba od razu wysyłać do dużego modelu. Decyduje o tym rodzaj formularza, a nie pewność modelu. Reszta zostaje w kaskadzie, więc większość oszczędności też zostaje.

## Poziom wysiłku

Zmiana modelu to nie jedyny sposób, żeby wydać mniej. Ten sam model może pracować szybko albo dokładnie. Steruje tym poziom wysiłku, po angielsku effort. Ma pięć stopni, od niskiego do maksymalnego. W Claude Code ustawiasz go poleceniem effort, a w API parametrem o tej samej nazwie. Wyższy oznacza więcej myślenia, więcej tokenów i dłuższe czekanie, a przy trudnych zadaniach zwykle lepszy wynik.

Poziom dobierasz do rodzaju zadania, a nie do całego systemu. Wyszukiwanie i drobne poprawki dobrze działają na niskim. Trudne szukanie błędów i praca nad architekturą zasługują na wysoki. Jeśli siedemdziesiąt procent pytań to proste sprawdzenia, które na niskim poziomie wypadają tak samo dobrze, tylko pozostałe trzydzieści kierujesz na wyższy. Maksymalny wysiłek wszędzie to zła odpowiedź.

## Myślenie

Poziom wysiłku wpływa przede wszystkim na to, ile model myśli. Zanim odpowie, może najpierw rozważyć problem, co nazywa się myśleniem, po angielsku thinking. Na obecnych modelach myślenie jest adaptacyjne, co znaczy, że Claude sam decyduje, ile go potrzeba, a ty wpływasz na to poziomem wysiłku. Na nowszych modelach Opus myślenia nie da się wyłączyć, a domyślny wysiłek jest średni. Dawniej ustawiało się stały budżet tokenów na myślenie. Nowe modele takie ustawienie odrzucają.

Przy myśleniu łatwo pomylić dwie rzeczy. Po pierwsze, myślenie płacisz jak zwykłe tokeny wyjściowe, nawet gdy go nie widzisz. Ukrycie go zmienia wygląd odpowiedzi, a nie rachunek. Po drugie, gdy agent używa narzędzi, jego myśli odsyłasz razem z wynikami, dokładnie w takiej postaci, w jakiej przyszły. Usuwanie ich dla oszczędności psuje ciąg rozumowania i może skończyć się błędem.

## Buforowanie promptu

Dotąd mówiliśmy o tym, co model pisze i myśli. Płacisz też za to, co czyta, a czyta dużo, bo nie pamięta poprzednich żądań. Za każdym razem wysyłasz wszystko od nowa: instrukcje, opisy narzędzi i całą historię. Buforowanie promptu, po angielsku prompt caching, sprawia, że za powtarzający się początek płacisz ułamek ceny. Na większości modeli to jedna dziesiąta, a na najnowszych jeszcze mniej. Zapisanie do bufora kosztuje trochę więcej niż zwykłe wysłanie, więc opłaca się wtedy, gdy ten sam początek wraca. Odczyty z bufora zwykle nie liczą się też do limitu tokenów wejściowych na minutę.

Buforowanie ma jeden warunek. Początek musi być identyczny co do znaku. Jeśli coś się w nim zmieni, wszystko, co stoi dalej, trzeba przeliczyć od nowa. Dlatego rzeczy stałe idą na początek, a zmienne na koniec. Aktualna godzina wpisana w pierwszym zdaniu promptu wyłącza całą oszczędność. Tak samo działa przypadkowa kolejność narzędzi. Miejsce, do którego system ma zapamiętać prompt, oznaczasz specjalnym znacznikiem, czyli punktem przerwania bufora.

Bufor nie żyje wiecznie. Domyślnie znika po pięciu minutach bez użycia. Jeśli pytania przychodzą falami co kwadrans, za każdym razem płacisz za zapis od nowa. Wybierasz wtedy bufor na godzinę. Jego zapis jest droższy, ale przetrwa przerwę między falami.

### Przypadek. Bufor, z którego nikt nie korzysta

Asystent prawny wysyła każde żądanie w tej samej kolejności. Najpierw krótka instrukcja, potem imię i rola użytkownika, potem podręcznik na sześćdziesiąt tysięcy tokenów, na końcu pytanie. Podręcznik jest dla wszystkich taki sam i zaraz za nim stoi punkt przerwania bufora. Mimo ośmiu tysięcy użytkowników dziennie odczytów z bufora prawie nie ma. Dlaczego?

### Rozwiązanie

Winne jest imię, które stoi przed podręcznikiem. Przez nie każdy użytkownik ma inny początek promptu, więc nikt nie korzysta z tego, co zapisano dla poprzedniego. Wystarczy przenieść imię i rolę za punkt przerwania, a na początku zostawić instrukcję i podręcznik.

## Agent, który za dużo kosztuje

Buforowanie obniża cenę powtarzanego tekstu, ale u agenta tego tekstu stale przybywa. Wyobraź sobie taki rachunek. Agent wykonuje dwadzieścia pięć kroków, każde narzędzie zwraca dwadzieścia tysięcy tokenów, a definicji narzędzi jest czterysta. Końcowa odpowiedź ma trzy zdania, ale koszt jest ogromny, bo w każdym kroku wędruje cała dotychczasowa historia.

Trzeba więc zmniejszyć to, co krąży. Porządkowanie kontekstu i wyszukiwanie narzędzi, które znasz z rozdziału drugiego, obniżają także rachunek. Dochodzą do nich dwa nowe sposoby.

Pierwszy sposób to mniej kroków. Jedno narzędzie, które załatwia całą sprawę, jest tańsze niż pięć wywołanych po kolei.

Drugi sposób to programowe wywoływanie narzędzi, po angielsku programmatic tool calling. Claude pisze krótki program, który sam wywołuje narzędzia i wybiera z wyników to, co potrzebne. Do rozmowy trafia tylko końcowy wynik. Przydaje się to, gdy trzeba przejrzeć tysiące rekordów, a potrzebna jest jedna suma.

## Równoległe wywołania narzędzi

Kroków ubywa także wtedy, gdy kilka rzeczy dzieje się naraz. Gdy Claude potrzebuje pogody w trzech miastach, może poprosić o wszystkie trzy naraz, w jednej odpowiedzi. Zamiast trzech rund masz jedną, więc jest szybciej i taniej.

Zysk zależy jednak od twojego kodu. Po pierwsze, wywołania trzeba naprawdę uruchomić jednocześnie, a nie jedno po drugim. Po drugie, wszystkie wyniki odsyłasz w jednej wiadomości, każdy z identyfikatorem swojego wywołania. Jeśli odeślesz je osobno, model z czasem przestanie prosić o kilka rzeczy naraz.

Równolegle da się robić tylko rzeczy niezależne. Gdy drugie wywołanie potrzebuje wyniku pierwszego, musi poczekać. Jeśli zależy ci na ścisłej kolejności, równoległość można wyłączyć.

## Strumieniowanie

Czasem pracy nie da się już skrócić. Liczy się wtedy to, co w tym czasie widzi użytkownik. Odpowiedź, która powstaje czterdzieści sekund, może przyjść na dwa sposoby. Albo cała na końcu, po czterdziestu sekundach pustego ekranu, albo słowo po słowie od pierwszej chwili. Ten drugi sposób to strumieniowanie, po angielsku streaming. Praca trwa tyle samo i kosztuje tyle samo, ale użytkownik od razu widzi, że coś się dzieje. Strumieniowanie chroni też długie odpowiedzi przed przekroczeniem limitu czasu połączenia.

Strumieniować można także argumenty narzędzia, na przykład treść długiego pliku, który agent właśnie zapisuje. Służy do tego opcja o nazwie eager input streaming. Obowiązuje wtedy ważna zasada: pokazuj postęp od razu, ale narzędzie uruchom dopiero wtedy, gdy masz komplet danych. Odpowiedź mogła przecież zostać ucięta przez limit tokenów. Sprawdzasz więc powód zakończenia i zgodność ze schematem. Jeśli czegoś brakuje, powtarzasz żądanie z większym limitem.

### Przypadek. Czterdzieści sekund ciszy

Narzędzie dla prawników pisze notatki przez około czterdzieści sekund. Co czwarty użytkownik traci cierpliwość, przerywa i wysyła prośbę jeszcze raz, a firma płaci podwójnie. Notatek nie można skrócić ani pogorszyć, a wybór modelu jest zamknięty. Co zostaje?

### Rozwiązanie

Zostaje strumieniowanie. Użytkownik zaczyna czytać po kilku sekundach i przestaje klikać. Samo strumieniowanie nie obniża ceny odpowiedzi, ale tutaj znikają podwójne żądania. Zwróć uwagę, jak scenariusz po kolei zamyka inne drogi: długość, jakość i model.

## Od czego zacząć przyspieszanie

Znasz już wszystkie sposoby. Trzeba jeszcze wiedzieć, po który sięgnąć najpierw. Gdy system jest za wolny, zaczynaj od zmian, które nie mogą zaszkodzić jakości. Są to buforowanie i strumieniowanie. Potem popraw samą pracę: równoległe wywołania, mniej kroków, krótsze odpowiedzi. Dopiero na końcu sięgaj po kompromisy, czyli niższy poziom wysiłku albo mniejszy model.

Jest jeszcze jedna możliwość. Na niektórych modelach działa tryb szybki, po angielsku fast mode. Ten sam model pisze wtedy szybciej, ale za wyższą cenę. Kupujesz czas, a nie jakość. W nocnych zadaniach nie ma to sensu, bo nikt na nie nie czeka i lepiej pasuje do nich tańsze przetwarzanie wsadowe.

## Limity dla klientów

Ostatni temat dotyczy firm, które sprzedają dostęp do AI swoim klientom.

### Przypadek. Limity, które przeciekają

Platforma sprzedaje raporty z miesięcznym limitem tokenów. Przed każdym żądaniem sprawdza licznik, a po nim dopisuje zużycie. Mimo to klienci, którzy wysyłają wiele żądań naraz, przekraczają limit nawet o czterdzieści procent. Drugi kłopot mają finanse. Wszyscy klienci korzystają z jednego klucza, więc nie da się porównać ich zużycia z rachunkiem. Jakie dwie zmiany są potrzebne?

### Rozwiązanie

Zacznijmy od licznika. Dziesięć żądań wysłanych w tej samej chwili widzi ten sam stan i każde uznaje, że miejsce jeszcze jest. Dlatego największe możliwe zużycie trzeba zarezerwować przed żądaniem, jedną niepodzielną operacją, a po odpowiedzi rozliczyć różnicę. Drugi kłopot rozwiązuje osobny klucz albo obszar roboczy dla każdego klienta. Raport dostawcy pokaże wtedy, ile zużył każdy z nich.

## Na koniec rozdziału

W pytaniach o koszt i szybkość najpierw ustal, co dokładnie boli: cena, całkowity czas czy samo czekanie na pierwsze słowa. Każdy z tych problemów ma inne rozwiązanie. Potem wybierz najmniej ryzykowne z tych, które scenariusz dopuszcza. Materiał mamy już za sobą. Został krótki rozdział o tym, jak czytać pytania.
