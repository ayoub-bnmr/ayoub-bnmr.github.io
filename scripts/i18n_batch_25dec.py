import json, os

FR = {
"wifi-keeps-disconnecting": {
 "title": "Le Wi-Fi se déconnecte sans arrêt ? Vérifiez d'abord ces quatre choses",
 "excerpt": "La plupart des coupures ont quatre causes : la distance, l'encombrement du canal, le band steering ou un téléphone qui met la radio en veille. Voici dans quel ordre les vérifier.",
 "query": "wifi se déconnecte sans arrêt",
 "body": """Une connexion Wi-Fi qui saute toutes les quelques minutes n'est généralement pas une box en panne. Dans la plupart des logements, c'est l'une de quatre choses, et vous pouvez trouver laquelle en une vingtaine de minutes, sans rien acheter.

## Commencez par l'endroit où ça arrive

Faites le tour de l'appartement avec le téléphone à la main et regardez le signal. S'il coupe dans une pièce et tient dans une autre, ce sont la distance et les murs, pas le fournisseur. S'il coupe partout en même temps, regardez la box et la ligne.

Notez l'heure de deux ou trois coupures avant de changer quoi que ce soit. Une régularité (tous les soirs, à chaque fois que le micro-ondes tourne, à chaque réveil d'un portable) désigne la cause plus vite que n'importe quel réglage.

## Vérifiez le canal avant d'accuser la box

En 2,4 GHz, presque tous les voisins sont sur le même canal. Ouvrez l'interface d'administration de la box et regardez la liste des canaux. Si votre réseau et trois autres partagent le canal 6, passez au 1 ou au 11 et retestez pendant une journée.

En 5 GHz, il y a plus de place, mais la portée est plus courte. Un téléphone qui saute sans cesse d'une bande à l'autre se déconnecte à chaque saut.

## Désactivez le band steering si vous pouvez

Le band steering donne un seul nom de réseau aux deux bandes et laisse la box décider. Quand la décision est mauvaise, le téléphone est poussé vers le 5 GHz en bout de portée et il décroche. Séparer les deux noms, par exemple maison et maison-5, vous rend le contrôle et ne coûte rien.

## Regardez le téléphone, pas seulement la box

Les téléphones et les portables mettent la radio Wi-Fi en veille pour économiser la batterie. Certains le font agressivement, et un téléchargement ou un appel saute avec elle. Dans les réglages Wi-Fi du téléphone, désactivez l'optimisation de batterie pour l'application qui décroche, et vérifiez si un VPN ou un DNS privé ne relance pas la connexion.

## La ligne, quand tout ce qui précède est bon

Si les coupures arrivent aussi en câble, le problème est en dehors du logement. Regardez le journal de la box pour les pertes de ligne et notez les heures. Un fournisseur peut agir sur des heures et un journal ; il ne peut rien faire avec « internet marche mal ».

## Ce que ceci ne couvre pas

Une box de plus de cinq ans, ou fournie il y a des années et jamais mise à jour, peut simplement être en fin de vie. La mise à jour du micrologiciel d'abord, le remplacement ensuite, mais seulement après les quatre vérifications ci-dessus."""
},
"scan-phone-for-spyware": {
 "title": "Comment analyser son téléphone contre les logiciels espions, et ce que l'analyse ne voit pas",
 "excerpt": "Les analyseurs intégrés cherchent les malwares connus. Un logiciel espion installé volontairement n'y figure pas : les réglages comptent donc plus que l'analyse.",
 "query": "analyser téléphone logiciel espion",
 "body": """Une analyse sur le téléphone attrape les malwares connus. Elle n'attrape pas le genre de logiciel espion installé volontairement par quelqu'un qui connaît votre code de déverrouillage, parce que ce logiciel ne figure pas dans la liste des malwares. Les deux vérifications valent la peine, et c'est la seconde que les gens sautent.

## Ce que fait l'analyse intégrée

Play Protect sur Android et l'équivalent sur iPhone comparent les applications installées à une liste de logiciels connus comme dangereux. Lancez-la, et lisez le résultat au lieu de passer l'écran. C'est rapide et ça ne coûte rien.

## Ce qu'elle ne trouvera pas

Un logiciel vendu comme « surveillance de téléphone » ou « contrôle parental » est installé par une personne, pas par un lien. Il utilise de vraies autorisations, il apparaît dans la liste des applications sous un nom ordinaire, et l'analyseur du magasin n'y voit rien d'anormal. Si quelqu'un a eu votre téléphone et votre code, ce n'est pas l'analyse qui compte.

## Les vérifications qui comptent

- Parcourez Réglages, Applications, et lisez chaque application que vous ne reconnaissez pas. Un logiciel de surveillance demande en général l'accessibilité, l'administration de l'appareil ou l'accès aux notifications.
- Ouvrez Réglages, Accessibilité, et regardez ce qui est activé. C'est là que se loge un enregistreur de frappe ou un lecteur d'écran.
- Ouvrez Réglages, Administrateurs de l'appareil, et retirez tout ce que vous n'avez pas installé.
- Sur iPhone, vérifiez Réglages, Général, VPN et gestion de l'appareil. Un profil que vous n'avez pas installé est le signal le plus fort qui existe.
- Vérifiez quels appareils sont connectés à votre compte Google ou Apple, et déconnectez ceux que vous ne connaissez pas.

## Si vous trouvez quelque chose

Ne le supprimez pas tant que vous réfléchissez encore à ce que vous allez faire. Prenez des captures d'écran d'abord, notez le nom de l'application et le jour où vous l'avez vue, puis retirez-la. Si l'affaire implique une personne avec qui vous vivez, les captures comptent plus que la suppression.

## Après la suppression

Changez les mots de passe des comptes qui comptent depuis un autre appareil, en commençant par la messagerie qui peut réinitialiser les autres. Activez la validation en deux étapes. Vérifiez l'adresse et le numéro de récupération de chaque compte, car c'est la porte qu'un intrus laisse ouverte.

## Ce que cette page ne fait pas

Elle ne dit pas si une application précise est un logiciel espion. Les noms changent, et une liste écrite ici serait fausse le mois prochain. Les autorisations et les sessions de compte sont la vérification qui dure."""
},
"delete-old-email-accounts": {
 "title": "Comment supprimer ses vieilles adresses e-mail sans perdre ce qui compte",
 "excerpt": "Une vieille adresse est un double des clés de votre vie actuelle. Fermez-la dans le bon ordre et vous gardez les comptes que vous utilisez encore.",
 "query": "supprimer vieille adresse email",
 "body": """Une adresse e-mail que vous n'utilisez plus reste un moyen d'entrer dans tout ce à quoi elle a servi. La fermer vaut la peine, mais l'ordre compte : fermée trop tôt, vous perdez les comptes qui ne peuvent être récupérés que par elle.

## D'abord, trouvez ce qui en dépend

Cherchez l'ancienne adresse dans votre boîte actuelle, et cherchez dans l'ancienne boîte les mots qui signalent un compte : bienvenue, vérifier, reçu, mot de passe. Notez chaque service qui écrit encore là et qui compte encore pour vous.

N'essayez pas de vous en souvenir. La liste est toujours plus longue que la mémoire, et celui que vous oubliez est celui qui vous enfermera dehors plus tard.

## Déplacez les comptes que vous gardez

Pour chaque service de la liste, connectez-vous et changez l'adresse pour celle que vous lisez vraiment. Changez aussi l'adresse de récupération, pas seulement l'adresse de contact : ce sont deux champs distincts et on oublie le second.

Quand un service refuse le changement d'adresse, décidez maintenant : garder l'ancienne boîte ouverte, ou fermer le compte chez ce service.

## Exportez ce que vous voulez garder

La plupart des fournisseurs proposent un téléchargement de la boîte. Faites-le avant de supprimer quoi que ce soit, et rangez-le ailleurs que dans le même compte. Une fois le compte fermé, le fournisseur ne le restaure pas, et le support ne peut pas rendre ce qui n'existe plus.

## Ensuite, fermez-la

Dans Gmail, le chemin est Paramètres, Comptes, puis l'option de suppression du compte, qui mène à une page expliquant ce qui disparaît. Dans Outlook, c'est la page de fermeture de compte. Les deux demandent une confirmation par mot de passe et les deux gardent un court délai de récupération.

Lisez ce délai avant de confirmer. Pendant celui-ci, une connexion annule la suppression, ce qui est utile si vous changez d'avis et dangereux si quelqu'un d'autre a encore le mot de passe.

## La partie qu'on oublie

Supprimer la boîte ne supprime pas l'adresse des carnets d'adresses des autres, des vieux reçus, ni des fuites de données. Si l'adresse apparaît dans une fuite, elle peut encore servir à deviner où vous êtes bancarisé. C'est pour cela que les comptes que vous gardez doivent avoir la validation en deux étapes sur la nouvelle adresse.

## Quand garder l'ancienne

Si l'adresse est celle de récupération d'un service que vous ne pouvez pas changer, gardez la boîte et cessez de l'utiliser pour du neuf. Une boîte vide qui ne reçoit rien est un prix modeste pour ne pas être enfermé dehors."""
},
}

ES = {
"wifi-keeps-disconnecting": {
 "title": "¿El Wi-Fi se desconecta todo el tiempo? Revisa primero estas cuatro cosas",
 "excerpt": "Casi todas las caídas tienen cuatro causas: distancia, canal saturado, band steering o un teléfono que duerme la radio. Este es el orden para revisarlas.",
 "query": "el wifi se desconecta",
 "body": """Una conexión Wi-Fi que se cae cada pocos minutos normalmente no es un router roto. En la mayoría de las casas es una de cuatro cosas, y puedes averiguar cuál en unos veinte minutos sin comprar nada.

## Empieza por dónde ocurre

Recorre la casa con el teléfono en la mano y mira la señal. Si se cae en una habitación y aguanta en otra, son distancia y paredes, no el proveedor. Si se cae en todas partes al mismo tiempo, mira el router y la línea.

Apunta la hora de dos o tres caídas antes de cambiar nada. Un patrón (cada noche, cada vez que funciona el microondas, cada vez que se despierta un portátil) señala la causa más rápido que cualquier ajuste.

## Revisa el canal antes de culpar al router

En 2,4 GHz casi todos los vecinos están en el mismo canal. Abre la página de administración del router y mira la lista de canales. Si tu red y otras tres comparten el canal 6, pasa al 1 o al 11 y prueba otro día.

En 5 GHz hay más espacio, pero el alcance es más corto. Un teléfono que salta de una banda a otra se desconecta en cada salto.

## Desactiva el band steering si puedes

El band steering da un solo nombre de red a las dos bandas y deja que el router decida. Cuando la decisión es mala, el teléfono queda empujado al 5 GHz en el límite de su alcance y se cae. Separar los dos nombres, por ejemplo casa y casa-5, te devuelve el control y no cuesta nada.

## Mira el teléfono, no solo el router

Los teléfonos y portátiles duermen la radio Wi-Fi para ahorrar batería. Algunos lo hacen de forma agresiva, y una descarga o una llamada se caen con ella. En los ajustes de Wi-Fi del teléfono, desactiva la optimización de batería para la aplicación que se cae, y comprueba si una VPN o un DNS privado está reiniciando la conexión.

## La línea, cuando todo lo anterior está bien

Si las caídas ocurren también por cable, el problema está fuera de casa. Mira el registro del router por si la línea se cae y anota las horas. Un proveedor puede actuar sobre horas y un registro; no puede hacer nada con «internet va mal».

## Lo que esto no cubre

Un router de más de cinco años, o uno instalado hace años y nunca actualizado, puede estar simplemente fallando. Primero la actualización del firmware, después el cambio, pero solo tras las cuatro revisiones anteriores."""
},
"scan-phone-for-spyware": {
 "title": "Cómo revisar el teléfono en busca de spyware, y lo que el análisis no ve",
 "excerpt": "Los análisis integrados buscan malware conocido. El spyware que instala a propósito alguien con tu código no está en esa lista, así que los ajustes importan más que el análisis.",
 "query": "revisar telefono spyware",
 "body": """Un análisis en el teléfono detecta malware conocido. No detecta el tipo de spyware que instala a propósito alguien que conoce tu código de desbloqueo, porque ese programa no está en la lista de malware. Las dos comprobaciones valen la pena, y la segunda es la que la gente se salta.

## Qué hace el análisis integrado

Play Protect en Android y el equivalente en iPhone comparan las aplicaciones instaladas con una lista de programas conocidos como maliciosos. Ejecútalo y lee el resultado en lugar de pasar de pantalla. Es rápido y no cuesta nada.

## Qué no va a encontrar

Un programa vendido como «monitorización de teléfono» o «control parental» lo instala una persona, no un enlace. Usa permisos reales, aparece en la lista de aplicaciones con un nombre corriente, y el análisis de la tienda no le ve nada raro. Si alguien tuvo tu teléfono y tu código, el análisis no es la comprobación que importa.

## Las comprobaciones que sí importan

- Recorre Ajustes, Aplicaciones, y lee cada aplicación que no reconozcas. Un programa de vigilancia suele pedir accesibilidad, administración del dispositivo o acceso a las notificaciones.
- Abre Ajustes, Accesibilidad, y mira qué está activado. Ahí es donde se sienta un registrador de teclas o un lector de pantalla.
- Abre Ajustes, Administradores del dispositivo, y quita todo lo que no hayas puesto tú.
- En iPhone, revisa Ajustes, General, VPN y gestión de dispositivos. Un perfil que no instalaste es la señal más fuerte que hay.
- Comprueba qué dispositivos tienen sesión abierta en tu cuenta de Google o de Apple, y cierra los que no conozcas.

## Si encuentras algo

No lo borres mientras sigues decidiendo qué hacer. Haz capturas primero, apunta el nombre de la aplicación y el día en que la viste, y luego retírala. Si la situación implica a una persona con la que vives, las capturas importan más que la retirada.

## Después de retirarlo

Cambia las contraseñas de las cuentas que importan desde otro dispositivo, empezando por el correo que puede restablecer las demás. Activa la verificación en dos pasos. Revisa la dirección y el número de recuperación de cada cuenta, porque esa es la puerta que un intruso deja abierta.

## Lo que esta página no hace

No dice si una aplicación concreta es spyware. Los nombres cambian, y una lista escrita aquí estaría mal el mes que viene. Los permisos y las sesiones de cuenta son la comprobación que dura."""
},
"delete-old-email-accounts": {
 "title": "Cómo borrar cuentas de correo antiguas sin perder lo que necesitas",
 "excerpt": "Una dirección vieja es una copia de las llaves de tu vida actual. Ciérrala en el orden correcto y conservas las cuentas que aún usas.",
 "query": "borrar cuenta de correo antigua",
 "body": """Una dirección de correo que dejaste de usar sigue siendo una forma de entrar en todo aquello para lo que se usó. Merece la pena cerrarla, pero el orden importa: si la cierras demasiado pronto, pierdes las cuentas que solo se pueden recuperar a través de ella.

## Primero, averigua de qué depende

Busca la dirección antigua en tu bandeja actual, y busca en la bandeja antigua las palabras que delatan una cuenta: bienvenido, verificar, recibo, contraseña. Apunta cada servicio que todavía escribe ahí y que aún te importa.

No intentes acordarte de memoria. La lista siempre es más larga de lo que la memoria sugiere, y el que olvidas es el que te deja fuera después.

## Mueve las cuentas que conservas

Para cada servicio de la lista, entra y cambia la dirección por la que realmente lees. Cambia también la dirección de recuperación, no solo la de contacto: son dos campos distintos y la gente olvida el segundo.

Cuando un servicio no permite cambiar la dirección, decide ahora: mantener abierto el buzón antiguo, o cerrar la cuenta en ese servicio.

## Exporta lo que quieras conservar

Casi todos los proveedores ofrecen una descarga del buzón. Hazla antes de borrar nada, y guárdala en un sitio que no sea la misma cuenta. Una vez cerrada la cuenta, el proveedor no la restaura, y el soporte no puede devolver lo que ya no existe.

## Luego ciérrala

En Gmail el camino es Ajustes, Cuentas, y la opción de eliminar tu cuenta, que lleva a una página que explica qué se borra. En Outlook es la página de cierre de cuenta. Las dos piden confirmar con contraseña y las dos dejan un plazo corto de recuperación.

Lee ese plazo antes de confirmar. Durante él, iniciar sesión cancela el borrado, lo que es útil si cambias de idea y peligroso si otra persona todavía tiene la contraseña.

## La parte que se olvida

Borrar el buzón no borra la dirección de las agendas de los demás, de los recibos viejos ni de las filtraciones de datos. Si la dirección aparece en una filtración, todavía puede servir para adivinar dónde tienes el banco. Por eso las cuentas que conservas deben tener la verificación en dos pasos en la dirección nueva.

## Cuándo conservar la antigua

Si la dirección es la de recuperación de algo que no puedes cambiar, mantén el buzón y deja de usarlo para nada nuevo. Un buzón vacío que no recibe nada es un precio pequeño por no quedarte fuera."""
},
}

base = "/workspace/tech/data/i18n"
for lang, new in (("fr", FR), ("es", ES)):
    path = os.path.join(base, lang, "articles.json")
    d = json.load(open(path, encoding="utf-8"))
    added = []
    for slug, entry in new.items():
        if slug not in d:
            d[slug] = entry
            added.append(slug)
    json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(lang, "added", added, "total", len(d))
