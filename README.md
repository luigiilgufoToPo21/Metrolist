# Metrolist — versione di Giovanni (rinascita)

Questa è la versione di Giovanni di Metrolist: una copia modificata del progetto originale [MetrolistGroup/Metrolist](https://github.com/MetrolistGroup/Metrolist), pensata per Android, con l'italiano completo e due correzioni.

## Scarica l'APK

- Release: [v14.2.1-rinascita-it](https://github.com/luigiilgufoToPo21/Metrolist/releases/tag/v14.2.1-rinascita-it)
- APK diretto: [Metrolist-v14.2.1-rinascita-it.apk](https://github.com/luigiilgufoToPo21/Metrolist/releases/download/v14.2.1-rinascita-it/Metrolist-v14.2.1-rinascita-it.apk)
- Codice: branch [rinascita](https://github.com/luigiilgufoToPo21/Metrolist/tree/rinascita)

## Cosa c'è dentro

- Base: Metrolist 14.2.1 (upstream `630437784`, 26 dicembre 2026).
- Italiano completo: tutte le 2.928 voci traducibili di `values-it/strings.xml` sono tradotte (142 nuove traduzioni). Restano in inglese solo le 275 voci marcate `translatable="false"` (nomi di marca, schermate di crash, strumenti di sviluppo), come previsto dal progetto.
- Fix di [#6833](https://github.com/MetrolistGroup/Metrolist/issues/6833) (PR upstream [#7002](https://github.com/MetrolistGroup/Metrolist/pull/7002)): i pulsanti collapse e cast della barra superiore del player usano gli stessi colori degli altri controlli.
- Fix di [#5351](https://github.com/MetrolistGroup/Metrolist/issues/5351) (PR upstream [#7003](https://github.com/MetrolistGroup/Metrolist/pull/7003)): il login Google su Android non finisce più sulla pagina Play Store.
- Triage delle 150 issue aperte: [ISSUE-TRIAGE.md](ISSUE-TRIAGE.md).

## Come provarla

L'APK è un debug universale, firmato con la chiave di debug. Si installa accanto all'app ufficiale: pacchetto `com.metrolist.music.debug`, nome "Metrolist Debug". Serve Android 7.0 o successivo. Al primo avvio bisogna consentire l'installazione dal browser o dal gestore file.

Non è una release ufficiale. Il progetto originale è [MetrolistGroup/Metrolist](https://github.com/MetrolistGroup/Metrolist), distribuito con licenza GPL-3.0.
