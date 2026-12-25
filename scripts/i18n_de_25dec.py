import json, os

DE = {
"wifi-keeps-disconnecting": {
 "title": "WLAN trennt sich ständig? Prüfen Sie zuerst diese vier Dinge",
 "excerpt": "Die meisten Abbrüche haben vier Ursachen: Entfernung, überfüllter Kanal, Band Steering oder ein Telefon, das das Funkmodul schlafen legt. In dieser Reihenfolge sollten Sie prüfen.",
 "query": "wlan trennt sich ständig",
 "body": """Eine WLAN-Verbindung, die alle paar Minuten abbricht, bedeutet meistens keinen defekten Router. In den meisten Wohnungen ist es eine von vier Sachen, und Sie finden in etwa zwanzig Minuten heraus, welche, ohne etwas zu kaufen.

## Fangen Sie dort an, wo es passiert

Gehen Sie mit dem Telefon durch die Wohnung und beobachten Sie das Signal. Wenn es in einem Zimmer abbricht und in einem anderen hält, sind es Entfernung und Wände, nicht der Anbieter. Wenn es überall gleichzeitig abbricht, schauen Sie auf den Router und die Leitung.

Notieren Sie die Uhrzeit von zwei oder drei Abbrüchen, bevor Sie etwas ändern. Ein Muster (jeden Abend, jedes Mal wenn die Mikrowelle läuft, jedes Mal wenn ein Laptop aufwacht) zeigt die Ursache schneller als jede Einstellung.

## Prüfen Sie den Kanal, bevor Sie den Router beschuldigen

Auf 2,4 GHz sitzen fast alle Nachbarn auf demselben Kanal. Öffnen Sie die Verwaltungsseite des Routers und sehen Sie sich die Kanalliste an. Wenn Ihr Netz und drei weitere den Kanal 6 teilen, wechseln Sie auf 1 oder 11 und testen Sie einen Tag lang.

Auf 5 GHz ist mehr Platz, aber die Reichweite ist kürzer. Ein Telefon, das ständig zwischen den beiden Bändern springt, trennt sich bei jedem Sprung.

## Schalten Sie Band Steering ab, wenn Sie können

Band Steering gibt beiden Bändern einen einzigen Netzwerknamen und lässt den Router entscheiden. Fällt die Entscheidung schlecht aus, wird das Telefon am Rand der Reichweite auf 5 GHz geschoben und bricht ab. Zwei getrennte Namen, zum Beispiel zuhause und zuhause-5, geben Ihnen die Kontrolle zurück und kosten nichts.

## Schauen Sie auf das Telefon, nicht nur auf den Router

Telefone und Laptops legen das WLAN-Modul schlafen, um Akku zu sparen. Manche tun das aggressiv, und ein Download oder ein Anruf bricht mit ihm ab. Schalten Sie in den WLAN-Einstellungen des Telefons die Akku-Optimierung für die App ab, die abbricht, und prüfen Sie, ob ein VPN oder ein privates DNS die Verbindung neu startet.

## Die Leitung, wenn alles oben in Ordnung ist

Wenn die Abbrüche auch per Kabel auftreten, liegt das Problem außerhalb der Wohnung. Sehen Sie im Protokoll des Routers nach Leitungsabbrüchen und notieren Sie die Uhrzeiten. Ein Anbieter kann mit Uhrzeiten und einem Protokoll arbeiten; mit „das Internet ist schlecht“ kann er nichts anfangen.

## Was hier nicht behandelt wird

Ein Router, der älter als fünf Jahre ist oder vor Jahren geliefert und nie aktualisiert wurde, kann einfach am Ende sein. Erst die Firmware aktualisieren, dann ersetzen, aber erst nach den vier Prüfungen oben."""
},
"scan-phone-for-spyware": {
 "title": "So prüfen Sie Ihr Telefon auf Spyware – und was die Prüfung nicht sieht",
 "excerpt": "Die eingebauten Scanner finden bekannte Schadsoftware. Gezielt installierte Spyware steht nicht auf dieser Liste, deshalb zählen die Einstellungen mehr als der Scan.",
 "query": "telefon auf spyware prüfen",
 "body": """Ein Scan auf dem Telefon findet bekannte Schadsoftware. Er findet nicht die Art von Spyware, die jemand absichtlich installiert, der Ihren Entsperrcode kennt, weil diese Software nicht auf der Schadsoftware-Liste steht. Beide Prüfungen lohnen sich, und die zweite ist die, die die Leute überspringen.

## Was der eingebaute Scan macht

Play Protect auf Android und das Gegenstück auf dem iPhone vergleichen installierte Apps mit einer Liste bekannter Schadsoftware. Starten Sie ihn, und lesen Sie das Ergebnis, statt wegzutippen. Es geht schnell und kostet nichts.

## Was er nicht finden wird

Software, die als „Telefonüberwachung“ oder „Kindersicherung“ verkauft wird, installiert ein Mensch, kein Link. Sie nutzt echte Berechtigungen, sie erscheint in der App-Liste unter einem gewöhnlichen Namen, und der Scanner des Stores sieht nichts Falsches daran. Wenn jemand Ihr Telefon und Ihren Code hatte, ist der Scan nicht die Prüfung, auf die es ankommt.

## Die Prüfungen, auf die es ankommt

- Gehen Sie Einstellungen, Apps durch und lesen Sie jede App, die Sie nicht erkennen. Eine Überwachungs-App verlangt meist Bedienungshilfen, Geräteverwaltung oder Zugriff auf Benachrichtigungen.
- Öffnen Sie Einstellungen, Bedienungshilfen, und sehen Sie nach, was aktiviert ist. Dort sitzt ein Tastenschreiber oder ein Bildschirmleser.
- Öffnen Sie Einstellungen, Geräteadministratoren, und entfernen Sie alles, was Sie nicht eingerichtet haben.
- Prüfen Sie auf dem iPhone Einstellungen, Allgemein, VPN und Geräteverwaltung. Ein Profil, das Sie nicht installiert haben, ist das deutlichste Signal, das es gibt.
- Prüfen Sie, welche Geräte in Ihrem Google- oder Apple-Konto angemeldet sind, und melden Sie die ab, die Sie nicht kennen.

## Wenn Sie etwas finden

Löschen Sie es nicht, solange Sie noch überlegen, was Sie tun. Machen Sie zuerst Bildschirmfotos, notieren Sie den App-Namen und den Tag, an dem Sie sie gesehen haben, und entfernen Sie sie dann. Wenn eine Person beteiligt ist, mit der Sie zusammenwohnen, zählen die Bildschirmfotos mehr als das Löschen.

## Nach dem Entfernen

Ändern Sie die Passwörter der wichtigen Konten von einem anderen Gerät aus, beginnend mit dem E-Mail-Konto, das die anderen zurücksetzen kann. Schalten Sie die Bestätigung in zwei Schritten ein. Prüfen Sie die Wiederherstellungsadresse und -nummer jedes Kontos, denn das ist die Tür, die ein Eindringling offen lässt.

## Was diese Seite nicht leistet

Sie sagt nicht, ob eine bestimmte App Spyware ist. Namen ändern sich, und eine hier geschriebene Liste wäre nächsten Monat falsch. Die Berechtigungen und die Kontositzungen sind die Prüfung, die bleibt."""
},
"delete-old-email-accounts": {
 "title": "Alte E-Mail-Konten löschen, ohne zu verlieren, was Sie brauchen",
 "excerpt": "Eine alte Adresse ist ein Ersatzschlüssel zu Ihrem heutigen Leben. Schließen Sie sie in der richtigen Reihenfolge, und Sie behalten die Konten, die Sie noch nutzen.",
 "query": "alte email konten löschen",
 "body": """Eine E-Mail-Adresse, die Sie nicht mehr nutzen, ist weiterhin ein Weg in alles, wofür sie je verwendet wurde. Sie zu schließen lohnt sich, aber die Reihenfolge zählt: zu früh geschlossen, verlieren Sie die Konten, die sich nur über sie wiederherstellen lassen.

## Finden Sie zuerst heraus, was davon abhängt

Suchen Sie die alte Adresse in Ihrem heutigen Postfach, und suchen Sie im alten Postfach nach den Wörtern, die ein Konto bedeuten: willkommen, bestätigen, Beleg, Passwort. Notieren Sie jeden Dienst, der noch dorthin schreibt und der Ihnen noch wichtig ist.

Versuchen Sie nicht, sich zu erinnern. Die Liste ist immer länger, als das Gedächtnis vermuten lässt, und der vergessene Dienst ist der, der Sie später aussperrt.

## Ziehen Sie die Konten um, die Sie behalten

Melden Sie sich bei jedem Dienst der Liste an und ändern Sie die Adresse auf die, die Sie wirklich lesen. Ändern Sie auch die Wiederherstellungsadresse, nicht nur die Kontaktadresse; das sind zwei getrennte Felder und das zweite wird übersehen.

Wenn ein Dienst die Adresse nicht ändern lässt, entscheiden Sie jetzt: das alte Postfach offen lassen oder das Konto bei diesem Dienst schließen.

## Exportieren Sie, was Sie behalten wollen

Die meisten Anbieter bieten einen Download des Postfachs an. Nehmen Sie ihn vor dem Löschen und legen Sie ihn an einem Ort ab, der nicht dasselbe Konto ist. Ist das Konto geschlossen, stellt der Anbieter es nicht wieder her, und der Support kann nicht zurückgeben, was nicht mehr existiert.

## Dann schließen Sie es

In Gmail führt der Weg über Einstellungen, Konten und die Option zum Löschen des Kontos, die auf eine Seite führt, die erklärt, was entfernt wird. In Outlook ist es die Seite zum Schließen des Kontos. Beide verlangen eine Bestätigung per Passwort, und beide lassen ein kurzes Wiederherstellungsfenster.

Lesen Sie dieses Fenster, bevor Sie bestätigen. Währenddessen hebt eine Anmeldung die Löschung auf, was nützlich ist, wenn Sie es sich anders überlegen, und gefährlich, wenn jemand anderes noch das Passwort hat.

## Der Teil, den man vergisst

Das Löschen des Postfachs löscht die Adresse nicht aus den Adressbüchern anderer, aus alten Belegen oder aus Datenlecks. Erscheint die Adresse in einem Leck, kann sie noch genutzt werden, um zu erraten, wo Sie bankgeschäftlich zu Hause sind. Deshalb sollten die Konten, die Sie behalten, die Bestätigung in zwei Schritten auf der neuen Adresse haben.

## Wann Sie die alte behalten

Wenn die Adresse die Wiederherstellungsadresse für etwas ist, das Sie nicht ändern können, behalten Sie das Postfach und nutzen es für nichts Neues mehr. Ein leeres Postfach, das nichts empfängt, ist ein kleiner Preis dafür, nicht ausgesperrt zu werden."""
},
}

p = "/workspace/tech/data/i18n/de/articles.json"
old = json.load(open(p, encoding="utf-8"))
json.dump(DE, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("de entries", len(DE), "replaced", len(old))

uip = "/workspace/tech/data/i18n/ui.json"
ui = json.load(open(uip, encoding="utf-8"))
if "de" not in ui["languages"]:
    ui["languages"].append("de")
    json.dump(ui, open(uip, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("languages now", ui["languages"])
