POSTS = [
dict(slug="phone-battery-drain-idle", category="Phones", image="img-battery-idle",
 title="Why Your Phone Battery Drains Fast When You Are Not Using It",
 excerpt="A phone that loses a third of its charge overnight is not broken. Something is waking it, and the battery screen names it.",
 body="""A phone that loses nothing while you use it and everything while it sits on a table has a specific kind of problem: something is running when the screen is off.

## Start at the battery screen

The phone already records this. Open Settings, then Battery, and look at what used power during the last day and, more usefully, since the last full charge. The list is ordered by consumption, and the top entry is the answer more often than not.

Look at two figures, not one: the share of the battery an app used, and how long it ran in the background. An app with a small share and hours of background time is a candidate. So is anything you barely use that still appears.

## The usual culprits

- Messaging and social apps with constant sync, especially several of them.
- Email set to fetch every few minutes instead of when it is opened.
- Cloud photo backup, which uploads at night on Wi-Fi.
- Location sharing, and any app tracking location in the background.
- Games left open in the background, which keep the processor awake.
- A weak mobile signal. The radio works harder to hold a bad connection, and this is one of the largest silent drains.

That last one explains a phone that drains at the office and not at home, with nothing in the battery list to show for it.

## What to change, in order

1. Set the worst offenders to restricted background activity. Notifications still arrive; the app stops waking the phone on its own.
2. Turn off background location for everything that does not need it.
3. Set email to manual or hourly fetch.
4. Restrict photo backup to charging and Wi-Fi, which it usually already is.
5. Check the signal. If it is one bar at your desk, that is the drain, and no setting fixes it.

## The overnight test

Charge to full, enable aeroplane mode, and leave it eight hours. If it loses almost nothing, the hardware is fine and the drain is software or signal. If it still loses a lot in aeroplane mode, the battery itself is worn or a system service is stuck, and the next step is a battery health check.

## What not to do

Closing every app by hand does not help on modern phones; reopening them costs more than leaving them. Battery-saving modes that throttle everything make the phone slow without fixing the cause. And a factory reset as a first move throws away the evidence you need.
"""),

dict(slug="phone-battery-draining-while-charging", category="Phones", image="img-charging-drain",
 title="Phone Battery Draining While Charging: What It Actually Means",
 excerpt="If the percentage falls while the cable is plugged in, the charger is losing to something. Here is how to find out what.",
 body="""A phone on a charger should gain charge. When the percentage stays flat or falls, one of three things is true: the charger is too weak, the cable is failing, or the phone is using more power than the charger supplies.

## First, is it charging at all?

Look for the charging indicator and the lock screen message. A cable that is loosely seated can show the icon while delivering almost nothing. Unplug it, look inside the port for lint, and plug it back firmly.

## The charger is weaker than the phone

Charging speed is set by the slower of the two: what the charger offers and what the phone accepts. A small old charger, a laptop USB port, or a car socket may supply less than the phone uses with the screen on, navigation running and a hotspot active. The battery falls because the load is higher than the input.

The test is simple: leave the phone idle with the screen off for thirty minutes. If it charges normally then, the charger is the limit, not the phone.

## The cable, which is the usual answer

Cables fail in ways that do not look like failure. The phone shows the charging icon, the current is a trickle, and the phone gets warm. Try a different cable known to work, then a different charger. If the combination changes the result, you have found it.

## Heat

A phone that is hot while charging slows its own charging deliberately. Charging under a pillow, in the sun, or while running a game will hold the percentage flat. Take the case off and charge it somewhere cool.

## When it is the battery

A battery that is years old and has lost capacity can behave strangely: it drops quickly, shuts down early, and charges slowly. The phone's battery health screen, where the system offers one, will say whether the cell is worn. A worn battery is replaced, not fixed by settings.

## The port

If nothing changes with a new cable and charger, the charging port may be damaged or dirty. A port that only charges at a certain angle is a port that needs cleaning or repair, and using it in that position for months is how it stops working altogether.
"""),

dict(slug="laptop-slow-startup-windows-11", category="Hardware", image="img-boot-slow",
 title="Laptop Slow to Start on Windows 11: What to Turn Off First",
 excerpt="A minute at the logo and another at the desktop is almost always startup programs and a full disk, not a worn-out machine.",
 body="""A laptop that takes two minutes to become usable is usually doing too much at login, not dying. The fix is a short list of settings, and it costs nothing.

## Separate the two delays

The first delay is before the desktop appears: firmware, then the operating system loading. The second is after you log in: programs starting, disks working, the desktop unresponsive.

Watch which one is long. A long first delay points to hardware or a failing disk. A long second delay is almost always startup programs.

## Turn off what starts with Windows

Open Task Manager and the Startup apps tab. Every entry has an impact rating. Disable what you do not need at login: chat clients, launchers, updaters, game stores, phone-link tools. Disabling here does not uninstall anything; the program still opens when you click it.

Leave the security software and the audio and graphics drivers alone.

## Check what is using the disk

Open Task Manager, sort by disk, and watch for a minute after login. On a machine with a mechanical disk, the system's own maintenance can keep it at 100 percent for minutes. On any machine, a stuck updater or a sync client does the same.

If the disk sits at 100 percent with little throughput, the storage is the bottleneck, and the honest upgrade is an SSD.

## Trim the extras

- One antivirus is enough. Two scanning each other halves the speed of everything.
- Browser extensions you do not remember installing slow every page load.
- Cloud sync clients that index the whole drive at login.
- A drive that is almost full slows everything: leave a tenth of it free.

## The settings that actually help

Turn on Fast Startup only if you shut down rather than restart; it does nothing for restarts. Keep the system updated, since storage and boot fixes arrive that way. And restart properly once a week: sleep for weeks leaves memory and handles in a state that no cleanup tool repairs.

## When it is the hardware

If startup is slow with a clean startup list, an SSD, and free space, check the drive's health with the manufacturer's tool. A drive reporting reallocated sectors or warnings is on its way out, and a clone to a new drive is cheaper than losing the machine.
"""),

dict(slug="laptop-wifi-slow", category="Internet", image="img-laptop-wifi",
 title="Laptop Wi-Fi Slow While Your Phone Is Fine: The Usual Causes",
 excerpt="Same network, same room, different result. The difference is usually the laptop's adapter, its power settings, or the band it chose.",
 body="""When a phone loads a page instantly and the laptop crawls on the same network, the router is not the problem. Something about the laptop's connection is.

## Check the band and the link rate

Open the network settings and look at the connection's details: the band (2.4 or 5 GHz) and the link speed. A laptop sitting on 2.4 GHz while the phone is on 5 GHz will be slower, especially in a building with neighbours. If the laptop supports 5 GHz and is on 2.4, that alone explains a lot.

Link speed also tells you whether the adapter negotiated properly. A modern adapter showing a very low rate is either far from the router or throttled by power settings.

## Power settings throttle the adapter

Laptops save power by reducing the wireless adapter's performance on battery. In the adapter's advanced settings there is usually a power-saving option; setting it to maximum performance while plugged in often fixes a laptop that is fast on mains and slow on battery.

Windows also has a power plan that can be set to efficiency mode. On a laptop that is slow only when unplugged, this is the first place to look.

## The adapter itself

A laptop with an old adapter is limited by it: an adapter that only handles one stream cannot match a phone with two. A USB Wi-Fi adapter is a cheap way to test the theory: if a plug-in adapter is fast on the same network, the built-in one is the limit.

## Drivers, and the ones Windows installs

The generic driver Windows installs works, but the manufacturer's driver often performs better and fixes dropped connections. Check the laptop maker's support page for the wireless adapter model, not just the laptop model.

## Interference and position

A metal desk, a laptop lid, a wall, and a microwave all matter. So does the router's own placement: inside a cupboard, behind a television, or on the floor.

## The test that settles it

Run a speed test on the phone and the laptop within a minute of each other, both on 5 GHz, both close to the router. If the laptop is still far behind, it is the laptop. If they match, the earlier slowness was the band or the position, and both are fixable without buying anything.
"""),

dict(slug="see-wifi-password-android", category="Internet", image="img-wifi-password",
 title="How to See the Wi-Fi Password on an Android Phone",
 excerpt="Android keeps the password of every network it has joined. Two taps show it, if you know where the setting lives.",
 body="""If a phone is already connected to a Wi-Fi network, it knows the password. Android will show it to you, and the route is short.

## The short version

Open Settings, then Network and Internet, then Internet (on some phones: Connections, then Wi-Fi). Tap the gear next to the network you are connected to, then Share or QR code. The phone asks you to confirm with the screen lock, then shows a QR code with the password printed underneath it.

The password appears as plain text under the code on most phones. If it does not, the QR code itself contains it: another phone can scan the code and join without typing anything.

## Why it asks for the screen lock

The password is treated as a secret, so Android requires your PIN, pattern or fingerprint before revealing it. This is also why the trick does not work on a phone you have just picked up: without the lock, there is no way in.

## What it does not do

It only shows networks the phone has saved. It cannot recover a password for a network you have never joined, and it cannot show a password you have deleted by forgetting the network.

If the network was set up by someone else and you never had the password, ask them. Guessing, or using an app that claims to crack Wi-Fi, does not work against modern encryption and usually installs something worse than it removes.

## Sharing without showing

The QR code is the cleaner option in a shop or an office: the other person scans it and joins, and the password is never spoken aloud or written down. On Android the same screen offers Share, which sends the code to a nearby contact.

## If the option is missing

Some manufacturers move the setting. Look under Wi-Fi, tap the connected network's name rather than the gear, and search the settings app for the word password. On phones with a heavily modified interface the entry may be called network details or network key.

## One precaution

A screenshot of that screen contains the password in readable text. Do not keep it in the gallery, and do not send it in a chat that others can see.
"""),

dict(slug="wifi-password-not-accepted", category="Internet", image="img-wifi-reject",
 title="Wi-Fi Password Not Accepted: Why the Right Password Fails",
 excerpt="When the password is correct and the phone still says it is wrong, the cause is usually the band, the encryption type, or a saved profile.",
 body="""The phone says the password is incorrect, and you are certain it is not. That message covers several different failures, and only one of them is about the password.

## The keyboard, first

A phone keyboard adds a space after a word, capitalises the first letter, or switches language mid-word. Tap the eye icon to reveal what you typed. A trailing space is the single most common cause of this message.

## The saved profile

If the phone connected before and the router's password has since changed, the phone keeps trying the old one and reports a wrong password. Open the network in Wi-Fi settings and choose Forget, then enter the password again.

## The band and the encryption

A router broadcasting the same network name on 2.4 and 5 GHz can confuse an older device. More often, the encryption type is the problem: a network set to WPA3-only refuses devices that only support WPA2. The phone does not say that; it says the password is wrong.

The fix is on the router: set WPA2/WPA3 mixed mode, or WPA2 if an older device has to connect. The router's administration page is usually at an address printed on the device, and the setting lives under wireless security.

## MAC filtering and access lists

If the router has a list of allowed devices, a new phone is refused and the message is the same. Check the router's connected-devices or access-control page.

## The captive portal case

On a hotel or cafe network, the password gets you onto the network and then a page asks you to accept terms. If that page never loads, the connection looks broken. Opening a plain HTTP page, or the address the network suggests, usually triggers it.

## The hardware case

If several devices fail with the same password, the password is wrong, or the router's security settings changed. If only one device fails, it is that device: forget the network, restart it, and try again. A phone that fails on every network has a software fault worth a settings reset of the network stack, which deletes saved networks and Bluetooth pairings and nothing else.
"""),
]
