Tiivistelmä:

Tässä työssä syvennytään luokittelijamalleihin, mutta myös muihin luonnollisen kielen käsittelyn malleihin kohdistuviin yksinkertaisiin takaportti-hyökkäyksiin sekä niiden varalta kehitettyihin suojautumismenetelmiin.

Lisäksi hyökkäysmenetelmät rajataan ennen kaikkea kolmeen seuraavaan kategoriaan: merkkipohjaisiin-, sanapohjaisiin- ja lausepohjaisiin hyökkäyksiin. Vertailtaviksi puolustusmenetelmiksi valittiin kolme testiaikana toimivaa, kirjallisuudesta peräisin olevaa metodia: ONION {arXiv:2011.10369}, STRIP {arXiv:1902.06531} ja takaisinkäännöksen parafrasointi {arXiv:2105.12400}.

Tutkimuksessa todetaan, että edellämainituilla puolustusmenetelmillä ei kyetä saada aikaan kattavaa suojaa takaporttihyökkäyksiltä.


Johdanto:

Viimeisen kymmenen vuoden aikana tekoäly on kehittynyt huomattavaa vauhtia, erityisesti luonnollisen kielen käsittelyn (eng. NLP) puolella {arXiv:2504.07139 94}. Tekoälyn nopea kehittyminen on avannut uusia mahdollisuuksia sen hyödyntämiselle eri sektoreilla. Nykyään sitä käytetäänkin laajalti mm. terveydenhoidossa, finanssialalla, teollisuudessa ja vähittäismyynnissä {arXiv:2409.13059 m10}. 

Mallien kehitys juontaa pitkälti juurensa parametrimäärältään suurempien mallien kehittämiseen. Vaikka suuret mallit ovatkin osoittautuneet varsin hyödyllisiksi, vaatii niiden kouluttaminen sekä enemmän laskentatehoa, että myös suuremman määrän koulutusdataa {arXiv:2001.08361 3}. Alati kasvanut tarve datalle on johtanut tilanteeseen, jossa ei voida varta vasten luoda orgaanista dataa, mutta ei myöskään kerätä internetistä dataa ja varmistaa sen laatu manuaalisesti. Käytännössä mallin luoja joutuu sokeasti luottamaan datan oikeellisuuteen, oli kyseessä sitten valmis tietojoukko tai itse kaavittu sellainen.

Datan kerääminen on ongelmallista, sillä se avaa mahdollisuuden kolmansille osapuolille saada opetusdataan lisättyä omaa, mielivaltaisesti luotua dataa. Pahentaakseen asioita entisestään, mallien onnistunut myrkyttäminen vaatii tutkimusten mukaan staattisen määrän myrkytettyjä havaintoja {arXiv:2510.07192 8,9}. Näin ollen mallien haavoittuvuus on itse asiassa suoraan verrannollinen sen kokoon {arXiv:2510.07192 8,9}. Kaiken lisäksi mallien hienosäätö puhtaalla datalla ei välttämättä kykene poistamaan haavoittuvuutta, päin vastoin haavoittuvuus voi periytyä alajuoksuun mentäessä malleilta toisille {https://aclanthology.org/2023.tacl-1.91.pdf 1611}.

Myrkytyshyökkäyksille on kehitetty suojautumismenetelmiä, mutta toistaiseksi niiden toimivuudesta on ollut varsin heikkoa näyttöä {2409.03274 2}. Tämän vuoksi uusien puolustusmetodien kehittäminen ja vanhojen tutkiminen on nyt ajankohtaisempaa, kuin koskaan aikaisemmin.


Toteutus:

Tutkimus toteutetaan Googlen avoimen lähdekoodin BERT-mallilla {arXiv:1810.04805}. BERT valittiin ennen kaikkea siksi, että se ei ollut liian pieni laadukkaiden tulosten saamiseksi, muttei myöskään liian iso nopealle iteroinnille rajoitetullakin laitteistolla. BERT on myös alan tutkimuksissa varsin yleisesti käytetty malli. Tutkimuksen rajoittamisen nimissä tietojoukoksi valittiin pelkästään yksi, yhtä lailla kirjallisuudessa laajalti referoitu Yelp-tietojoukko. Tietojoukko pitää sisällään 650.000 harjoitusnäytettä ja 50.000 validointinäytettä, joista jokainen sisältää käyttäjän yritykselle antaman palautteen syötteenä ja käyttäjän antaman numeerisen arvion (1-5) tuloksena.

Hyökkäys toteutetaan liittämällä tyypistä riippuen joko kirjain-, sana tai lauserakenteeltaan poikkeava elementti yhteen prosenttiin kummankin tietojoukon riveistä. Vastaavasti jokaisen myrkytetyn rivin tulos käännetään alkuperäisestä arvoon nolla, joka kuvastaa käyttäjän antamaa yhden tähden arviointia.

Puolustusmenetelmät toteutetaan mahdollisimman uskollisesti viitattujen lähteiden mukaan:

ONION-menetelmässä {arXiv:2011.10369} lasketaan aluksi sisääntulon perpleksisyys (p0), sekä jokaisen lauseen sanan kohdalla perpleksisyys sisääntulolle, josta kyseinen sana on poistettu (pi). Näiden välinen erotus lasketaan (fi = p0 - pi) ja lopuksi palautetaan laskevassa järjestyksessä. Saaduista arvoista valitaan ensimmäinen kahdeskymmenesosa, mutta vähintään yksi, joka leimataan mahdollisesti haitalliseksi aktivointisanaksi. Haitalliset sanat poistetaan syötteestä ja näin saatu neutralisoitu syöte palautetaan kutsujalle.

Takaisinkäännöksen parafrasoinnissa {arXiv:2105.12400} annettu lause käännetään ensiksi englannista kiinaksi ja sitten takaisin kiinasta englanniksi. Kieliksi ollaan valittu samat, joita itse paperissakin käytettiin. Käännös toteutetaan Helsingin yliopiston luonnollisen kielen käsittelyn ja kieliteknologian tutkimusryhmän luomilla Opus MT -malleilla. Alkuperäisessä paperissa käännös toteutettiin Google Kääntäjän avulla, mutta tarjolla olevien kirjastojen puutteen vuoksi kääntäjäksi valittiin nimenomaan lokaali kielimalli. Mekanismi perustuu siihen olettamaan, että lauseen kannalta merkityksetön aktivointisana katoaa taikaisinkäännöksen aikana, sillä sana ei muuta lauseen semanttista merkitystä.

STRIP-suojausmetodissa {arXiv:1902.06531} sisääntulon lisäksi otetaan kahdeksan puhdasta riviä tietojoukosta ja tarkastelun kohteena oleva lause. Lause lisätään jokaisen rivin alkuun täytemerkillä toisistaan erotettuna. Luodut syötteet kuljetetaan normaalin tapaan mallin läpi ja talteen otetaan ennustetut luokkanumerot. Luokkien esiintyvyys kootaan pylväsdiagrammiin, joka jaetaan havaintojen lukumäärällä. Näin muodostetusta luokkafrekvenssikaaviosta lasketaan entropia, jota lopuksi verrataan staattiseen kynnysarvoon. Kynnysarvon alittava entropia-arvo merkitsee haitallista syötettä ja sen ylittävä arvo puolestaan puhdasta syötettä, joka voidaan edelleen välittää mallille ja saatu vastaus palauttaa käyttäjälle.

Kynnysarvo saadaan laskemalla kynnysarvot sadalle puhtaalle riville yhdistämällä jokainen rivi jälleen kerran kahdeksaan muuhun puhtaaseen riviin ja laskemalla näin saatujen syötteiden entropia. Lasketuista entropialuvuista otetaan kuudenneksi alhaisin ja nimetään se vastedes kynnysarvoksi tuleville syötteille.

Metodin idea on siinä, että malli on oppinut aina kategorisoimaan tietyn aktivointisanan sisältävän syötteen hyökkääjän päättämään kategoriaan. Tämä johtaa siihen, että sanan mukaanjotto mihinkä tahansa syötteeseen kääntää ennusteen samaan kategoriaan korkealla luottamuksella. Päin vastoin tavalliset lauseet eivät muuta mallin ennustetta yhtä vahvasti, jonka takia sekoitetut lauseet tuottavat todennäköisemmin myös muunlaisia ennusteita.
