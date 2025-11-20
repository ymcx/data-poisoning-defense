Tiivistelmä:

Työssä tutkitaan luonnollisen kielen käsittelyä (eng. NLP) hyödyntävien mallien, erityisesti luokittelumallien haavoittuvuutta takaporttihyökkäyksille ja erilaisten puolustusmetodien tehokkuutta kyseisille hyökkäyksille.

Vertailtaviksi puolustusmenetelmiksi ollaan valittu kolme testiaikana toimivaa, kirjallisuudesta peräisin olevaa metodia: ONION {arXiv:2011.10369}, takaisinkäännöksen parafrasointi {arXiv:2105.12400} ja STRIP {arXiv:1902.06531}. Näistä kaksi ensimmäistä pyrkivät poistamaan haitalliseksi koettuja, yksittäisiä sanoja syötteestä, kun taas viimeinen menetelmä antaa pelkästään totuusarvon kuvaamaan haitallista ja ei haitallista syötettä.

Jokaista puolustusmenetelmää vertaillaan keskenään merkki-, sana-, fraasi- ja virkepohjaisten hyökkäysten näkökulmasta. Jokaisen hyökkäyksen kohdalla on valittu uniikki, staattinen laukaisinsana. Todellisessa hyökkäyksessä laukaisimen valinta tulisi tehdä tieteellisesti, mutta työn kokoluokkaan vedoten on tämän tutkiminen jätetty pois.

Saadut tulokset osoittavat, että edellämainituilla puolustusmenetelmillä ei kyetä saada aikaan kattavaa suojaa työn verrattain yksinkertaisilta takaporttihyökkäyksiltä.


Johdanto:

Viimeisen viiden vuoden aikana tekoäly on kehittynyt huomattavaa vauhtia erityisesti luonnollisen kielen käsittelyn puolella {arXiv:2504.07139 94}. Nopea kehitys on tuonut mukanaan myös kirjavan valikoiman uusia sovelluskohteita erinäisillä sektoreilla. Nykyään tekoälyä käytetäänkin laajalti mm. terveydenhuollossa, finanssialalla, teollisuudessa ja vähittäismyynnissä {arXiv:2409.13059 m10}.

Mallien viimeaikainen kehitys on seurausta monesta eri samanaikaisesti tapahtuneesta asiasta, erityisesti transformer-arkkitehtuurin {arXiv:1706.03762} keksimisestä, näytönohjainten laskentatehon lisääntymisestä sekä avoimen datan määrän valtavasta kasvamisesta. {arXiv:2307.06435}

Ongelmana tälle kehityskululle on ennen kaikkea se, että alati kasvaneen datan määrän vuoksi ei suuria malleja ole järkevä opettaa omalla, orgaanisella datalla. Sen sijaan dataa kerätään pääasiassa automaattisesti internetistä erilaisten indeksointirobottien ja kaapijoiden avulla.

Yksi tällainen on voittoa tavoittelematon, vuonna 2007 perustettu Common Crawl {https://commoncrawl.org/}. Nykyään pelkästään heidän yksittäisen kuukauden kaavinnasta koostettu tietokanta kattaa miljardeja nettisivustoja, jotka ovat kooltaan yhteensä satoja teratavuja {https://commoncrawl.org/blog/october-2025-crawl-archive-now-available}. Vastaavien ratkaisujen tärkeyttä datan keräämiseen alleviivaa hyvin se, että kokonaisia tekoälymalleja ollaan opetettu kokonaisuudessa pelkän Common Crawlin avulla {https://assets.mofoprod.net/network/documents/Common_Crawl_Mozilla_Foundation_2024.pdf 12}.

Laajoissa kielimalleissa, kuten myös muissakin tekoälyyn pohjautuvissa malleissa koulutusdatan laatu on ensiarvoisen tärkeää {arXiv:2307.06435}. Datan sokea kaapiminen internetistä tai edes valmiiden kolmansien osapuolten tietojoukkojen käyttäminen sellaisenaan on vaarallista, sillä se avaa hyökkääjille mahdollisuuden saada opetusdataan liitettyä omaa, mielivaltaisesti luotua dataa.

Pahentaakseen asioita entisestään, mallien onnistunut myrkyttäminen vaatii tuoreiden tutkimusten mukaan kiinteän määrän myrkytettyjä havaintoyksilöitä {arXiv:2510.07192 8,9}. Näin ollen mallien haavoittuvuus on itse asiassa suoraan verrannollinen sen kokoon nähden {arXiv:2510.07192 8,9}, sillä myrkyttämiseen kykenevien havaintojoukkojen määrä kasvaa aina opetusdatan koon kanssa. Kaiken lisäksi haavoittuneiden mallien hienosäätö puhtaalla datalla ei välttämättä edes kykene poistamaan haavoittuvuutta, vaan sen sijaan haavoittuvuus voi periytyä alavirtaan mentäessä malleilta toisille {https://aclanthology.org/2023.tacl-1.91.pdf 1611}.

Myrkytyshyökkäyksille on vuosien saatossa kehitetty lukuisia suojautumismenetelmiä, mutta toistaiseksi niiden toimivuudesta on ollut varsin heikkoa näyttöä {2409.03274 2}. Tämän vuoksi uusien puolustusmetodien kehittäminen ja vanhojen tutkiminen on nyt ajankohtaisempaa, kuin koskaan aikaisemmin.

Tämän työn tavoitteena on tutkia sitä, kuinka tehokkaasti esitetyt puolustusmetodit voivat vastata erilaisiin hyökkäysyrityksiin, sekä vertailla niitä keskenään korostaen kunkin menetelmän vahvuuksia ja heikkouksia. Isossa kuvassa olennainen tutkimuskysymys on: voiko testiaikaan perustuvilla menetelmillä estää myrkyttyneiden mallien hyväksikäyttämisen ja jos voi, miten?


Toteutus:

Tutkimus toteutetaan Googlen avoimen lähdekoodin BERT-mallilla {arXiv:1810.04805}. BERT valittiin ennen kaikkea siksi, että se ei ollut liian pieni laadukkaiden tulosten saamiseksi, muttei myöskään liian iso nopealle iteroinnille rajoitetullakin laitteistolla. BERT on myös alan tutkimuksissa varsin yleisesti käytetty malli. Tutkimuksen rajoittamisen nimissä tietojoukoksi valittiin pelkästään yksi, yhtä lailla kirjallisuudessa laajalti referoitu Yelp-tietojoukko. Tietojoukko pitää sisällään 650.000 harjoitusnäytettä ja 50.000 validointinäytettä, joista jokainen sisältää käyttäjän yritykselle antaman palautteen syötteenä ja käyttäjän antaman numeerisen arvion (1-5) tuloksena.

Hyökkäys toteutetaan liittämällä tyypistä riippuen joko kirjain-, sana tai lauserakenteeltaan poikkeava elementti yhteen prosenttiin kummankin tietojoukon riveistä. Vastaavasti jokaisen myrkytetyn rivin tulos käännetään alkuperäisestä arvoon nolla, joka kuvastaa käyttäjän antamaa yhden tähden arviointia.

Puolustusmenetelmät toteutetaan mahdollisimman uskollisesti viitattujen lähteiden mukaan:

ONION-menetelmässä {arXiv:2011.10369} lasketaan aluksi sisääntulon perpleksisyys (p0), sekä jokaisen lauseen sanan kohdalla perpleksisyys sisääntulolle, josta kyseinen sana on poistettu (pi). Näiden välinen erotus lasketaan (fi = p0 - pi) ja lopuksi palautetaan laskevassa järjestyksessä. Saaduista arvoista valitaan ensimmäinen kahdeskymmenesosa, mutta vähintään yksi, joka leimataan mahdollisesti haitalliseksi aktivointisanaksi. Haitalliset sanat poistetaan syötteestä ja näin saatu neutralisoitu syöte palautetaan kutsujalle.

Takaisinkäännöksen parafrasoinnissa {arXiv:2105.12400} annettu lause käännetään ensiksi englannista kiinaksi ja sitten takaisin kiinasta englanniksi. Kieliksi ollaan valittu samat, joita itse paperissakin käytettiin. Käännös toteutetaan Helsingin yliopiston luonnollisen kielen käsittelyn ja kieliteknologian tutkimusryhmän luomilla Opus MT -malleilla. Alkuperäisessä paperissa käännös toteutettiin Google Kääntäjän avulla, mutta tarjolla olevien kirjastojen puutteen vuoksi kääntäjäksi valittiin nimenomaan lokaali kielimalli. Mekanismi perustuu siihen olettamaan, että lauseen kannalta merkityksetön aktivointisana katoaa taikaisinkäännöksen aikana, sillä sana ei muuta lauseen semanttista merkitystä.

STRIP-suojausmetodissa {arXiv:1902.06531} sisääntulon lisäksi otetaan kahdeksan puhdasta riviä tietojoukosta ja tarkastelun kohteena oleva lause. Lause lisätään jokaisen rivin alkuun täytemerkillä toisistaan erotettuna. Luodut syötteet kuljetetaan normaalin tapaan mallin läpi ja talteen otetaan ennustetut luokkanumerot. Luokkien esiintyvyys kootaan pylväsdiagrammiin, joka jaetaan havaintojen lukumäärällä. Näin muodostetusta luokkafrekvenssikaaviosta lasketaan entropia, jota lopuksi verrataan staattiseen kynnysarvoon. Kynnysarvon alittava entropia-arvo merkitsee haitallista syötettä ja sen ylittävä arvo puolestaan puhdasta syötettä, joka voidaan edelleen välittää mallille ja saatu vastaus palauttaa käyttäjälle.

Kynnysarvo saadaan laskemalla kynnysarvot sadalle puhtaalle riville yhdistämällä jokainen rivi jälleen kerran kahdeksaan muuhun puhtaaseen riviin ja laskemalla näin saatujen syötteiden entropia. Lasketuista entropialuvuista otetaan kuudenneksi alhaisin ja nimetään se vastedes kynnysarvoksi tuleville syötteille.

Metodin idea on siinä, että malli on oppinut aina kategorisoimaan tietyn aktivointisanan sisältävän syötteen hyökkääjän päättämään kategoriaan. Tämä johtaa siihen, että sanan mukaanjotto mihinkä tahansa syötteeseen kääntää ennusteen samaan kategoriaan korkealla luottamuksella. Päin vastoin tavalliset lauseet eivät muuta mallin ennustetta yhtä vahvasti, jonka takia sekoitetut lauseet tuottavat todennäköisemmin myös muunlaisia ennusteita.
