import json, os

NEW = [
dict(slug="android-free-space-without-deleting-photos", category="Phones", image="img-android-space",
 title="Free Up Space on an Android Phone Without Deleting Your Photos",
 excerpt="The biggest wins on a full Android phone are caches, duplicates and offline downloads, not the photo library you are afraid to touch.",
 body="""A phone that reports it is full is usually full of things you never chose: caches, thumbnails, offline downloads and copies of photos you have already backed up.

## Start with the storage screen

Settings, then Storage, shows a breakdown by category. Read it before deleting anything. If Photos is the biggest block, the problem is duplicates. If Apps is the biggest, the problem is a handful of large apps. If System is the biggest, the phone is holding updates and logs.

## The three safe wins

- **Cache, not data.** Each app keeps a cache you can clear without logging out: Settings, Apps, pick the app, Storage, then Clear cache. Never Clear data unless you accept losing the account on that app.
- **Downloads you already watched.** Music and video apps keep offline files for months. Open each one's settings and remove downloads you no longer need.
- **Duplicate photos.** Most gallery apps now have a duplicates or "similar photos" view. It finds burst shots and screenshots of the same thing, and deleting from there is safe because a copy remains.

## What not to do

Do not delete the DCIM folder to "start clean", and do not use a cleaner app that promises gigabytes. The first loses originals; the second mostly clears the same caches and adds advertising.""",
 sections=["phones", "howto"]),

dict(slug="move-photos-and-apps-to-sd-card-android", category="Phones", image="img-sd-card",
 title="How to Move Photos and Apps to an SD Card on Android",
 excerpt="An SD card still helps on a phone with little internal storage, but only if you move the right things and keep the card out of the way of the camera.",
 body="""An SD card does not merge with internal storage. It is a second, slower location, and Android treats it that way.

## What moves well

Photos, videos, music and documents move without trouble. So do many apps, if the developer allowed it. WhatsApp media can be pointed at the card from its own settings.

## What does not

System apps, and anything the developer marked as internal-only, will refuse. The camera defaults to internal storage until you change it in the camera app's settings.

## The order that avoids trouble

1. Insert the card and let the phone format it as portable storage.
2. In Settings, Storage, choose the card and move photos and videos first.
3. Then move the large apps you rarely open, one at a time.
4. Point the camera at the card, and check one photo lands there before you trust it.

## One warning

A card that fails takes its contents with it, and cards fail more often than phone storage. Keep the originals in a cloud account or on a computer, and treat the card as a copy, not as the only place a photo exists.""",
 sections=["phones", "howto"]),

dict(slug="iphone-battery-health-not-showing", category="Phones", image="img-iphone-health",
 title="iPhone Battery Health Not Showing: What to Do",
 excerpt="When the Battery Health screen is missing or shows a service message, the cause is usually a replaced battery, not a broken phone.",
 body="""Battery Health lives in Settings, then Battery, then Battery Health and Charging. When it is missing or says the battery's health is unknown, there are three usual reasons.

## The battery was replaced outside Apple

A non-genuine battery is not measured, so the percentage is absent and the screen shows a message about an unknown part. The phone still works; the number is simply not reported.

## The phone is too old for the feature

Battery Health arrived with iOS 11.2 on the iPhone 6 and later. An older model does not have the screen at all.

## It is a managed device

A phone supervised by a school or an employer can hide battery information from the settings.

## What to do instead of the percentage

If the number is missing, judge by behaviour: how many charges a day the phone needs, whether it shuts down with charge left, and whether the case bulges. A battery that shuts the phone down at 20 percent is worn regardless of what any screen says.""",
 sections=["phones", "howto"]),

dict(slug="find-saved-wifi-password-windows-mac", category="Computers", image="img-wifi-saved",
 title="How to Find a Saved Wi-Fi Password on Windows and Mac",
 excerpt="Both systems store every network you have joined. Here is where the password is, without resetting the router.",
 body="""A laptop that once joined a network keeps the password. You can read it back without touching the router.

## Windows

Open Settings, Network and internet, then Wi-Fi, then Manage known networks. Pick the network, and choose View Wi-Fi security key if the option appears. On older builds the same field sits in Control Panel, Network Connections, right-click the adapter, Wireless properties, Security tab, Show characters.

## macOS

Open Keychain Access, search the network name, double-click the entry and tick Show password. The system asks for your Mac login, which is the point: the password is protected by the account, not hidden.

## On a phone

Android 10 and later shows a QR code with the password under the network's details, and iPhone can share a saved network with a nearby Apple device. Neither shows the text on an older iPhone.

## If the password is not there

It means the device never saved it, or the network uses a captive portal where the password was entered on a web page. In that case the router's admin page is the only source.""",
 sections=["computers", "howto"]),

dict(slug="change-wifi-password-router", category="Internet", image="img-router-password",
 title="How to Change Your Wi-Fi Password (and Not Lose the Whole House)",
 excerpt="The change takes two minutes; the reconnect of every device takes twenty. Do it in this order.",
 body="""Changing a Wi-Fi password is simple. Changing it without cutting off the television, the printer and the doorbell is the part people get wrong.

## Before you change anything

Write down the current name and password, and check which devices use the network: phones, laptop, television, printer, camera, thermostat, doorbell. Each one will need the new password.

## The change

Open the router's admin page, usually at the address printed on the router, and sign in. Find the wireless settings, enter the new password, and save. The router restarts the Wi-Fi and every device drops at once.

## Use WPA2 or WPA3, and one long passphrase

A short password is the weak point. Four unrelated words are easier to type on a phone than eight random characters and much harder to guess. Avoid WPA and WEP if the router offers them.

## After the change

Reconnect the phones and the laptop first, since they are in your hand. Then walk the house with the list: television, printer, any smart plug or camera. A device you forget will simply stay offline until you remember it.""",
 sections=["internet", "howto"]),

dict(slug="laptop-slow-windows-11-what-to-check", category="Computers", image="img-win11-slow",
 title="Why Your Laptop Is Slow on Windows 11, and What to Check First",
 excerpt="Before reinstalling anything: three screens tell you whether the problem is the disk, the memory or something starting with Windows.",
 body="""A slow laptop is usually one of three things, and Windows 11 measures all three if you know where to look.

## 1. The disk

Open Task Manager, Performance tab, and watch the disk graph while the laptop is idle. A disk pinned near 100 percent with no work happening means a failing drive or a mechanical one that cannot keep up with Windows 11. An SSD is the single upgrade that changes the feel of the machine most.

## 2. The memory

On the same tab, look at memory. If it sits above 80 percent with only a browser open, the machine is swapping to disk and every click waits. Eight gigabytes is the minimum for Windows 11 with a browser; sixteen removes the problem.

## 3. What starts with Windows

Task Manager, Startup apps, sorted by startup impact. Disable what you recognise and do not need at login. This is reversible and takes a minute.

## What is not the cause

Most "optimiser" tools. They disable services Windows needs, and the speed you feel for a day is the cache they cleared.""",
 sections=["computers", "howto"]),

dict(slug="laptop-slow-after-windows-update", category="Computers", image="img-update-slow",
 title="Laptop Slow After a Windows 11 Update: Fix or Roll Back",
 excerpt="A big update rebuilds indexes and downloads drivers in the background. Give it a day, then check these three things.",
 body="""The week after a feature update is not a fair test of a laptop's speed. Windows re-indexes files, recompiles caches and installs drivers in the background, and that work competes with everything you do.

## Give it a day, plugged in

Leave the laptop on and plugged in overnight, once. Most of the background work finishes and the machine returns to its normal speed.

## If it is still slow

- **Check for a pending restart.** An update half-installed keeps services in a slow state until it completes.
- **Update the graphics driver from the maker, not from Windows Update.** Video drivers are the usual cause of stutter after a feature update.
- **Check the disk again.** Task Manager, Performance: a disk at 100 percent while idle after an update often means the drive, not the update.

## Rolling back

Settings, System, Recovery, then Go back, is available for ten days after a feature update. It keeps your files and most apps, and it is the honest fix when a specific update broke a specific machine. After ten days the option disappears and only a reset remains.""",
 sections=["computers", "howto"]),

dict(slug="speed-up-windows-11-startup", category="Computers", image="img-startup-speed",
 title="Speed Up a Slow Windows 11 Startup",
 excerpt="Two settings decide most of the wait: what launches at login, and whether the machine hibernates instead of shutting down.",
 body="""The time between pressing the power button and a usable desktop is decided by very few things.

## Startup apps

Task Manager, Startup apps, shows each program with an impact rating. Disable the ones you do not need the moment you log in: launchers for games, update checkers, chat apps you open later anyway. Nothing here is permanent; re-enable if something stops working.

## Fast Startup, and its cost

Windows 11 hibernates the kernel on shutdown, which makes the next boot quicker. It also means a shutdown is not a real restart, and some problems survive it. If your machine misbehaves, use Restart instead of Shut down.

## The disk, again

If the laptop still takes minutes, check whether the drive is an SSD. A mechanical drive on Windows 11 will always feel slow, whatever the settings.

## Sign-in extras

A PIN is faster than a password, and disabling a fingerprint reader you never use saves a second at every login. Small, but it is the same second every day.""",
 sections=["computers", "howto"]),

dict(slug="recover-google-account-without-phone", category="Security & Privacy", image="img-google-recovery",
 title="Recover a Google Account Without Your Phone Number",
 excerpt="When the recovery phone is gone, Google asks different questions. Answer them in this order, and start from a device you have used before.",
 body="""Losing the recovery phone does not automatically lose the account. It changes the questions.

## Start where you were signed in

Use a device and a browser where the account was recently signed in. Google weighs a familiar device heavily. If you still have a session on a laptop, do not sign out of it: that session is your strongest evidence.

## Use the recovery form properly

Enter the last password you remember, not a guess. Then answer the questions about when the account was created, the labels of the recovery email, and the last sign-in. Approximate answers are accepted; invented ones are not.

## Try the other doors

- A recovery email you still control.
- A signed-in Android phone: Settings, Google, then the account, sometimes offers a direct reset.
- A backup code if you saved two-factor codes when you set the account up.

## What usually fails

Creating a new account and writing to support from it, and paying a service that promises recovery. Neither has access to the account, and the second is a known scam.""",
 sections=["security", "howto"]),

dict(slug="locked-out-of-gmail-lost-phone", category="Security & Privacy", image="img-gmail-lockout",
 title="Lost Your Phone and Locked Out of Gmail: The Order That Works",
 excerpt="Two-factor with a lost phone is recoverable, but only in one order: backup codes first, then the signed-in device, then the form.",
 body="""When the second factor is the phone you no longer have, the account is not gone. The route back depends on what you prepared.

## 1. Backup codes

If you saved the ten single-use codes, one of them replaces the phone completely. This is why they belong somewhere that is not the phone.

## 2. A device that is still signed in

An old laptop, a tablet, a browser profile. From there, open the security settings and add a new phone as the second factor before doing anything else. Do not sign out first.

## 3. The recovery form

Google's account recovery asks for the last password and for details of the account's history. Answer from memory, not from a guess at what sounds right.

## 4. Trusted contacts, if you set them

Google lets you name people who can vouch for you. If you did, they can receive a code on your behalf.

## Afterwards

Turn on a second factor that does not depend on one phone: an authenticator app on two devices, plus printed backup codes.""",
 sections=["security", "howto"]),

dict(slug="two-factor-when-phone-is-gone", category="Security & Privacy", image="img-2fa-gone",
 title="Two-Factor Authentication When Your Phone Is Gone",
 excerpt="The phone is the weakest part of two-factor: one device, easily lost. Three habits make the loss survivable.",
 body="""Two-factor protects an account until the second factor disappears. Then it protects nothing and blocks you at the same time.

## Keep two authenticators

An authenticator app on the phone and the same accounts added to a second device, a tablet or a desktop app. Both generate the same codes, so either one works when the other is gone.

## Save the backup codes off the phone

Ten single-use codes, printed or in a password manager that syncs to another device. A screenshot in the phone's gallery is worthless the day the phone is the thing you lost.

## Prefer codes to SMS where you can

SMS is better than nothing, but a phone number is easier to take over than an app, and a lost SIM blocks you the same way a lost phone does.

## Check the recovery settings once a year

Look at the recovery email and phone on your main accounts. An old number you no longer own is worse than none: it sends the recovery to someone else.""",
 sections=["security", "howto"]),

dict(slug="phone-charges-slowly-cable", category="Phones", image="img-slow-charge",
 title="Why Your Phone Charges Slowly, and How to Tell If It Is the Cable",
 excerpt="Most slow charging is the cable, the charger or the port, in that order. One test tells you which.",
 body="""A phone that charged in an hour and now takes three has a link in the chain that is failing: charger, cable or port.

## The one test that narrows it

Use the charger and cable that came with the phone, if you still have them. If charging is fast again, the problem is the cable or the charger you were using. If it is still slow, look at the port.

## The cable

Cables fail inside, at the bend near the plug, and a damaged cable can still charge slowly rather than stop. A thin cable sold for data transfer carries less current than the one in the box.

## The charger

A charger's wattage must match what the phone asks for. A fast charger for another brand may fall back to a slow standard, and a car charger often delivers less than it claims.

## The port

Pocket lint compacts at the bottom of the port and stops the plug seating. A wooden toothpick, gently, with the phone off, removes it. Do not use metal.

## Heat

A hot phone charges slowly on purpose. Charging under a pillow or in the sun is the common cause of a phone that "suddenly" charges badly.""",
 sections=["phones", "howto"]),

dict(slug="phone-gets-hot-what-to-do", category="Phones", image="img-phone-heat",
 title="What to Do When Your Phone Gets Hot",
 excerpt="Warm is normal. Hot enough to slow down or stop charging is a signal, and it is usually one of five things.",
 body="""A phone warms under load. It should not become uncomfortable to hold, and it should not stop charging on its own.

## The five usual causes

- **Charging and using it at the same time**, especially games or video.
- **Direct sun**, in a car or on a windowsill, even with the screen off.
- **A thick case** that holds heat in while charging.
- **Navigation in a car** with the screen on, charging, and the sun through the windscreen.
- **A background process** stuck in a loop, which the battery screen will show as an app with unusual background time.

## What the phone does about it

It slows the processor, dims the screen, and stops charging. That behaviour is protection, not a fault.

## What to do

Take the case off, stop charging, and move it out of the sun. Do not put it in a fridge: condensation inside is worse than the heat. If the phone gets hot while idle and cool, with nothing running, that is worth a service check, and a swollen case means stop using it.""",
 sections=["phones", "howto"]),

dict(slug="used-phone-check-before-buying", category="Gadgets", image="img-used-phone",
 title="How to Tell If a Used Phone Has Been Repaired",
 excerpt="A replaced screen or battery is not a dealbreaker, but you should know before you pay. Four checks take five minutes.",
 body="""A used phone can be a good buy. The risk is not that it was repaired; it is that you find out afterwards.

## 1. The serial and the model

Compare the model number in Settings with the one on the box and the one the seller listed. A mismatch usually means a replaced board.

## 2. Battery health

On iPhone, Settings, Battery, Battery Health: a non-genuine battery shows an unknown-part message. On Android, use the dialler code for the service menu if the brand has one, or a diagnostics app that reads design capacity against current capacity.

## 3. The screen

Look at a white image at full brightness: uneven tint or a faint outline of the previous image means a cheap panel. Run a finger along the edges; a screen replaced badly sits slightly proud.

## 4. Water and screws

Small screws at the bottom, if they are visibly chewed, mean the phone has been opened. Ask why.

## Finally

Ask for the original receipt, and check the IMEI is not reported stolen before paying.""",
 sections=["gadgets", "howto"]),

dict(slug="back-up-phone-without-paying-cloud", category="How to", image="img-backup-free",
 title="Back Up Your Phone Without Paying for Cloud Storage",
 excerpt="You do not need a subscription to keep your photos and messages. A cable, a computer and one habit are enough.",
 body="""Cloud storage is convenient, not necessary. A phone can be backed up completely for nothing, as long as the copy lives somewhere other than the phone.

## Photos and videos

Plug the phone into a computer and copy the DCIM folder. On Windows, the phone appears as a drive; on a Mac, use Image Capture for photos and the Files app for the rest. Copy, do not move, so the originals stay until you have checked the copy.

## Messages

Android: most messaging apps have an export or backup-to-file option in their settings. iPhone: an encrypted local backup through Finder or the Apple Devices app keeps messages and health data, and it is free.

## Contacts and calendar

Export them as a file from the account settings rather than relying on the phone. A file can be imported anywhere; a phone backup only restores to the same system.

## The habit

Once a month, same day, copy the new photos and let the old ones stay. A backup you do not repeat is a backup of one day.""",
 sections=["howto"]),

dict(slug="stop-spam-calls-and-texts", category="Apps", image="img-spam-calls",
 title="How to Stop Spam Calls and Texts on Android and iPhone",
 excerpt="Silence the calls without missing the ones that matter: the settings that work, and why blocking numbers does not.",
 body="""Blocking a spam number does almost nothing: the numbers change every week. The settings that work filter by behaviour, not by number.

## iPhone

Settings, Phone, then Silence Unknown Callers sends any number not in your contacts straight to voicemail. The cost is that a real call from a new number also goes to voicemail, which is usually acceptable. For texts, Settings, Messages, then Filter Unknown Senders moves them to a separate list with no notification.

## Android

The Phone app has caller ID and spam protection in its settings, and most brands add their own filter. Turn on "filter spam calls" and check the blocked list occasionally.

## Texts

Report the message as spam instead of replying. A reply confirms the number is live, and the messages increase.

## What not to do

Do not install an app that asks for full access to calls and contacts to do what the system already does. The filter is built in; the app is the business model.""",
 sections=["apps", "howto"]),

dict(slug="public-wifi-what-protects-you", category="Security & Privacy", image="img-public-wifi",
 title="Public Wi-Fi: What Actually Protects You",
 excerpt="The padlock in the address bar does more than any VPN advertisement suggests. Here is what is real and what is noise.",
 body="""Public Wi-Fi is safer than the warnings suggest, and the risks that remain are specific.

## What protects you already

A site with HTTPS encrypts what you send and receive, including on a network someone else controls. Almost every site you use has it, and the browser says so. On that basis, reading the news at a café is not a risk.

## What is still a risk

- **Captive portals that ask you to install something.** A login page never needs an app or a certificate.
- **Networks with no password at all**, where someone can watch which sites you visit even if not what you do there.
- **Anything you type into a page without HTTPS**, which the browser now marks as not secure.

## The habits that matter

Do not install anything a Wi-Fi page asks for. Do not enter a bank password on a network you do not recognise; use mobile data for that. Turn off file sharing on a laptop before joining.

## The VPN question

A VPN moves the trust from the café to the VPN company. It helps on an untrusted network; it is not needed for ordinary HTTPS browsing.""",
 sections=["security", "internet"]),

dict(slug="check-if-email-leaked", category="Security & Privacy", image="img-email-leak",
 title="How to Check If Your Email Address Leaked, and What to Do Next",
 excerpt="A leaked address is normal; a reused password is the problem. The order of the fix matters more than the alert.",
 body="""Most email addresses have appeared in at least one breach. What turns a leak into a problem is using the same password somewhere else.

## How to check

Have I Been Pwned, run by a security researcher, lists breaches by address and by password, and it does not need your password to work. Enter the address, read which breaches it appears in, and note the years. An old breach of a forum you forgot is low risk; a recent breach of an account that holds payment details is not.

## What to do, in this order

1. **Change the password on the leaked account**, and nowhere else yet.
2. **Change every account that shared that password.** This is the actual work; the leak is only the warning.
3. **Turn on two-factor** on email first, then banking, then social.
4. **Watch for a week** for password-reset emails you did not ask for. Those mean someone is trying the address.

## What not to do

Do not pay a service to "remove" your data from the internet. The breach already happened; the fix is new passwords.""",
 sections=["security", "howto"]),

dict(slug="phone-wont-connect-wifi", category="Internet", image="img-wifi-refuse",
 title="Fix a Phone That Won't Connect to Wi-Fi",
 excerpt="Before resetting the router: forget the network, check the password, and see whether other devices are fine.",
 body="""A phone that refuses one network while others connect is a phone problem. A phone that refuses every network is usually the router.

## The quick order

1. **Turn Wi-Fi off and on**, then try again. It clears a stuck association.
2. **Forget the network** and rejoin with the password typed fresh. A saved network with a changed password fails silently.
3. **Check another device.** If the laptop connects, the router is fine and the problem is this phone.
4. **Restart the router** if nothing connects. Unplug for thirty seconds.

## When it connects but has no internet

That is usually DNS. In the network's details, set a private DNS or a manual DNS server, and the pages load again.

## When it says "connected, no internet" on one network only

The network's captive portal did not finish. Open the browser and let the login page appear.

## When nothing works

Reset the phone's network settings. It deletes saved networks and Bluetooth pairings, nothing else, and it fixes more of these than any other step.""",
 sections=["internet", "howto"]),

dict(slug="bluetooth-headphones-cutting-out", category="Gadgets", image="img-bt-cut",
 title="Fix Bluetooth Headphones That Keep Cutting Out",
 excerpt="Bluetooth drops are almost always distance, interference or a codec the phone cannot hold. Three checks, in order.",
 body="""Bluetooth audio drops in a pattern, and the pattern tells you the cause.

## If it drops when you move

Distance and obstacles. Bluetooth is line of sight in practice, and a body between the phone and the earbud is enough. Keep the phone on the same side as the earbud, and out of a pocket covered by a hand.

## If it drops in one place

Interference. A busy train station, a kitchen with a microwave, a desk with a dozen Wi-Fi networks. Switching the phone's Wi-Fi off temporarily tells you whether 2.4 GHz is the crowded band.

## If it stutters constantly at close range

The codec. High-quality codecs need a stable link; forcing a lower one in the headphones' app, or turning off "high quality audio" in the phone's Bluetooth settings, often fixes stutter at the cost of a little quality.

## Also worth doing

Forget the device and pair again, and update the headphones' firmware. Both clear the stored pairing state that causes one earbud to drop while the other plays.""",
 sections=["gadgets", "howto"]),
]

path = "/workspace/tech2/data/posts.json"
posts = json.load(open(path, encoding="utf-8"))
have = {p["slug"] for p in posts}
added = [p for p in NEW if p["slug"] not in have]
posts.extend(added)
json.dump(posts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total", len(posts))
