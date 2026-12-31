import json, os

NEW = [
dict(slug="sim-card-not-detected", category="Phones", query="sim card not detected",
 title="SIM Card Not Detected: What to Check, in Order",
 excerpt="A phone that says no SIM is usually reporting a seating problem, a dirty contact or a carrier setting, not a dead card. Work through it in this order.",
 body="""A phone that says "no SIM" or "SIM not detected" is reporting a physical connection first and a carrier problem second. The order below goes from the cheapest check to the one that costs money, so you do not buy a new SIM before you have to.

## Take it out and put it back

Power the phone off, remove the tray with the tool or a bent paperclip, and look at the card. If it is a nano-SIM in an adapter, the adapter is a common culprit: the card sits a fraction of a millimetre high and loses contact. Put the card straight into the tray without an adapter if the tray is cut for nano-SIM.

Wipe the gold contacts with a dry cloth, not your finger. Blow out the tray slot. Seat the card with the cut corner matching the diagram, then power on. This fixes a large share of "not detected" messages, especially after a drop or a repair.

## Rule out the phone before the card

Put the SIM in another phone. If the other phone sees it, the card is fine and the problem is in your phone's reader or software. If neither phone sees it, the card or the account is the problem, and the next stop is the carrier.

On a dual-SIM phone, try the other slot. A slot that has never worked is often disabled in settings rather than broken.

## Settings that look like a hardware fault

- **Airplane mode left on** hides the network without saying why.
- **SIM disabled in settings.** Android has a per-SIM toggle; iPhone has Turn On This Line.
- **Carrier lock.** A phone bought second-hand or imported may be locked to another network and refuse a local SIM. The settings screen usually says "SIM not supported" rather than "not detected".
- **eSIM confusion.** A phone set to an eSIM profile can report the physical slot as empty until you switch the active line.

## When the carrier is the answer

If the card fails in two phones, ask the carrier to check the line status. A SIM can be suspended for an unpaid bill, deactivated after a long idle period, or replaced after a reported loss. A replacement SIM usually costs little and keeps the number.

## What not to do

Do not sand or scrape the contacts. Do not push a card in without the tray. And do not keep restarting the phone hoping for a different result: if the card is not read twice in a row after a clean reseat, the fault is not going to clear itself.""",
 sections=["gadgets", "howto"]),

dict(slug="usb-drive-not-recognized", category="How-to", query="usb drive not recognized windows 11",
 title="USB Drive Not Recognized on Windows 11: What to Try First",
 excerpt="Windows can ignore a working USB drive for four different reasons. This order finds which one without formatting anything.",
 body="""A USB stick or external drive that does not appear in File Explorer is usually one of four things: the port, the drive letter, the partition table, or the drive itself. Work down the list before you format anything, because formatting destroys what you are trying to read.

## Start with the port and the cable

Try another port, and on a desktop use one on the back panel rather than the front. Try another cable if the drive uses one. A drive that spins up or lights up is getting power, which rules out the cable for power but not for data.

Then open Disk Management: right-click Start, choose Disk Management. If the drive appears there but not in File Explorer, the hardware is fine and the problem is above it.

## The drive has no letter

A drive can be healthy and still invisible because Windows never assigned it a letter, which happens after it was used on a Mac or in a camera. In Disk Management, right-click the volume, choose Change Drive Letter and Paths, then Add. Do not choose Format.

## The partition table is unreadable

If Disk Management shows the disk as "Not initialized" or as unallocated space, stop. Initialising wipes the partition table. If the drive holds data you need, that is the moment to use recovery software or a repair shop, not to click OK.

## The drive is failing

Signs of a dying drive: it appears and disappears, makes clicking sounds, or shows as RAW. Copy anything you can read immediately, in small batches, before doing anything else.

## Fixing the controller without losing data

- **Reinstall the USB driver.** Device Manager, Universal Serial Bus controllers, right-click the failing entry, Uninstall, then restart.
- **Power cycle the port.** Shut the machine down fully, unplug it, hold the power button for fifteen seconds, then start again. This clears a stuck controller state that a restart alone does not.
- **Try another computer.** Two machines that both ignore the drive point at the drive. One machine that sees it points at Windows.

## Format only as a last step

If the drive is empty, unreadable everywhere, and you have nothing to lose, formatting in Disk Management is the correct final move. Choose exFAT if the drive will move between Windows, Mac and phones. Choose NTFS if it stays on Windows and holds files over 4 GB.""",
 sections=["computers", "howto"]),

dict(slug="phone-camera-blurry", category="Phones", query="phone camera blurry",
 title="Phone Camera Blurry or Foggy: Clean It, Then Check These",
 excerpt="Most blurry phone photos come from a smeared lens, a scratched cover or a case that traps dust. The rest are settings and focus.",
 body="""A phone camera that suddenly takes soft photos is usually not broken. The lens is dirty, the glass over it is scratched, or something in the settings changed. Check in that order, because cleaning is free and a repair is not.

## Clean the lens properly

Breathe on the lens and wipe it with a clean cotton cloth, not a tissue and not your sleeve. A single fingerprint over the lens turns a sharp photo into a hazy one, and the effect is strongest with a light source in frame.

If the phone lives in a pocket with keys, the glass over the lens may be scratched. Hold the phone at an angle under a lamp: fine scratches show as a spiderweb. A deep scratch on the cover glass diffuses light and no setting fixes it. On many phones that glass is a cheap part to replace on its own.

## Fog inside the lens

A camera that looks foggy from the inside, usually after a humid day or a swim, has moisture behind the glass. Leave the phone in a dry warm place with the SIM tray open overnight. Do not use a hair dryer, and do not put it in rice. If the fog returns, the seal is gone and the camera module needs replacing.

## Focus and settings

- **Macro mode stuck on.** Some phones switch to a close-focus mode near an object and stay there. Move the phone back and tap the subject.
- **A case or a lens protector.** Thick cases can cover the laser autofocus window or the extra lens. Take the case off and shoot one photo to compare.
- **Dirty autofocus window.** On phones with laser autofocus, a smudge over that small window makes focus hunt.
- **Digital zoom.** Every phone gets soft at high zoom. Two steps of zoom is fine; ten is not.

## When it is the hardware

Blurry photos on one lens only, a rattle when you shake the phone, or focus that never locks at any distance all point at the camera module. Test each lens separately by covering the others: if only the wide lens is soft, you know which part to replace and you can ask for that part by name.

## A quick test that settles it

Photograph a page of text in good light, at arm's length, with the case off and the lens cleaned. If the text is crisp in the centre but soft at the edges, that is normal lens behaviour. If it is soft everywhere, the camera or the glass in front of it is the problem.""",
 sections=["gadgets", "howto"]),

dict(slug="stop-spam-calls", category="How-to", query="stop spam calls",
 title="How to Stop Spam Calls on iPhone and Android",
 excerpt="The built-in silencers handle most spam calls on both systems. What they cannot do, and what to do about the rest, is below.",
 body="""Spam calls are cheap to make, so blocking one number changes nothing: the next call comes from a different one. What works is filtering by behaviour rather than by number, and both iPhone and Android now do that built in.

## iPhone

Turn on Silence Unknown Callers in Settings, Phone. Calls from numbers not in your contacts go straight to voicemail and appear in Recents. Your contacts, and numbers you have called recently, still ring. This single switch removes most spam.

The catch is real: a delivery driver or a clinic calling from an unknown number also goes to voicemail. If you are waiting for one of those, turn it off for the day.

Carriers add a second layer. Most large carriers offer a free spam filter in their app or on the account page, and it labels suspected spam before the phone rings. Enable it: it works on calls that Silence Unknown Callers lets through.

## Android

Android's Phone app has Caller ID and spam protection in its settings. Turn it on. Samsung phones add a separate spam filter under Call settings. Google's Pixel and most stock Android builds also have a "Filter spam calls" switch that stops the call from ringing.

For repeat offenders, block and report in the call log. Reporting feeds the shared database, which is the part that helps other people too.

## What not to do

Do not press a number to "be removed from the list". To a spam operator that confirms a live line, and the calls increase. Do not call back a missed call from an unknown number: return-call scams rely on you paying a premium rate.

## Texts are a different problem

Spam texts are filtered separately. On iPhone, filter unknown senders in Messages. On Android, the Messages app has a spam and blocked folder. Report a text as junk rather than deleting it, so the filter learns.

## If it keeps happening

Ask the carrier to change your number only as a last resort. Before that, check whether your number is exposed on a public page, a marketplace listing or an old forum post: removing it there reduces the calls more than any app.""",
 sections=["howto", "security"]),

dict(slug="smart-tv-apps-not-working", category="How-to", query="smart tv apps not working",
 title="Smart TV Apps Not Working: Why, and What Actually Fixes It",
 excerpt="A TV whose apps stopped opening is usually out of storage, out of date, or cut off from its own update server. Here is the order that works.",
 body="""A smart TV is a computer with a bad remote. When apps stop opening, freeze, or disappear from the home row, the cause is almost always one of four things: storage, an expired certificate, the network, or the manufacturer dropping support.

## Restart the TV properly

Hold the power button on the remote until the screen goes black, then unplug the TV for a minute. A short press only puts the TV to sleep, and sleep does not clear the app memory. This fixes more frozen apps than any other single step.

## Check the date and time

Apps fail to open when the TV's clock is wrong, because every secure connection depends on the date. If the TV shows a date months in the past, it cannot verify the app store's certificate and every app that needs the internet fails at once. Set the clock to automatic, or correct it by hand.

## Storage and updates

A TV with a full app partition cannot install updates, and an app that cannot update often refuses to start. Delete apps you do not use, clear each app's cache in its settings, then check for a system update.

Manufacturers also retire apps. When a TV is more than about five years old, the built-in apps for streaming services start to disappear one by one because the TV's software is too old for the service's requirements. That is not a fault you can fix.

## The network is not always the network

If only some apps fail, the network is probably fine: a TV with no internet fails everywhere at once. If everything fails, test with a phone hotspot. A TV that works on the hotspot has a DNS or router problem, not a TV problem.

## When a cheap box is the honest answer

If the TV is otherwise good and only its apps are dead, a streaming stick costs less than a repair and gets updates for years. Plug it into an HDMI port, set the TV to that input, and stop using the built-in apps. Keep the TV's own software for picture settings only.

## Before you buy anything

Write down which apps fail and whether the failure is the same on every one. That single note tells a repair shop, or you, whether the problem is the TV's software or one app's account.""",
 sections=["gadgets", "howto"]),

dict(slug="transfer-photos-phone-to-laptop", category="How-to", query="transfer photos from phone to laptop",
 title="How to Transfer Photos From Phone to Laptop, With or Without a Cable",
 excerpt="A cable is still the fastest and most reliable route. The wireless options work, but each has a catch worth knowing before you start.",
 body="""Transferring photos sounds trivial until you have ten thousand of them and the first method you try renames everything. The route you pick decides whether the originals keep their dates and quality.

## With a cable

On Android, plug in, then choose File Transfer or MTP on the phone's notification. The phone appears in File Explorer and the photos are in DCIM. Copy, do not move, until you have checked the destination: a move that fails halfway leaves you with neither copy.

On iPhone, plug in and trust the computer, then import through the Photos app on Windows or Image Capture on a Mac. Copying through File Explorer shows the phone as a camera and gives you folders by date, which is fine for a one-off and awkward for a big library.

## Without a cable

- **Cloud photo service.** Google Photos or iCloud will sync originals if you pay for storage, and compressed copies if you do not. Compressed copies are fine for sharing and poor as an archive.
- **Nearby Share, AirDrop or Quick Share.** Fast, lossless, and limited to a few hundred photos at a time.
- **A messaging app.** The worst option for photos: it recompresses, strips the date, and often strips the location. Use it for one picture, never for a library.

## Keep the dates

The single thing people regret is losing capture dates. Copy the files as files, not through an app that renames them, and check one copied photo's properties before you delete anything from the phone. If the date survived, the copy is sound.

## A routine that scales

Connect the phone, copy the newest month's folder to the laptop, verify the count matches the phone, then delete from the phone. Doing one month at a time keeps both copies small enough to check, and it never leaves you with a half-finished move of everything.

## The second copy

A laptop is not a backup. Once the photos are on the laptop, copy that folder to an external drive or a cloud folder. Two copies in the same bag is one copy.""",
 sections=["howto", "gadgets"]),

dict(slug="phone-overheating-while-charging", category="Phones", query="phone overheating while charging",
 title="Phone Overheating While Charging: What Causes It and What Helps",
 excerpt="Fast charging makes heat by design. The problem starts when the heat cannot escape, and the fixes are about where and how the phone charges.",
 body="""Every phone gets warm while charging: converting power into stored energy loses some of it as heat. What matters is whether the heat can leave the phone. When it cannot, charging slows, the battery ages faster, and in the worst case the phone stops charging to protect itself.

## The three common causes

- **A thick case on a fast charger.** The case is insulation. Charge with the case off if the phone gets hot enough to notice through it.
- **Charging on a bed, a sofa or a pillow.** Fabric holds heat and blocks the vents. A hard surface is cooler by several degrees.
- **Charging in the sun or in a hot car.** A phone that starts at 35 degrees has nowhere to put the heat it makes.

## Fast charging is not the enemy, heat is

A 65 W charger heats the phone more than a 10 W one, for less time. If the phone only gets hot on the fast charger and stays warm for hours afterwards, the charger is doing its job and the battery is the part under stress. Charging overnight on a slow charger in a cool room is gentler on the battery than a fast top-up in a hot car.

## What the phone does about it

Modern phones throttle: they slow the charge, dim the screen, or stop charging entirely and show a temperature warning. That behaviour is protection, not a fault. Do not put the phone in the fridge or freezer to cool it: condensation inside is worse than the heat.

## When it is a real fault

A phone that gets hot while idle, or hot in the same spot on the back every time, has a hardware problem: a failing battery, a swollen cell, or a charging port with debris shorting a pin. A battery that is visibly swelling, lifting the screen or the back cover, is a stop-now problem. Stop charging it, keep it away from anything flammable, and get it replaced.

## Simple habits that work

Charge on a hard surface with the case off. Take the phone off the charger once it is full. Avoid charging and gaming at the same time. And if the phone is hot, let it cool before you plug it in: charging a hot battery is the case the chemistry handles worst.""",
 sections=["gadgets", "howto"]),

dict(slug="email-hacked-what-to-do", category="Security", query="email hacked what to do",
 title="Email Hacked: What to Do Next, in Order",
 excerpt="The first hour decides how much the attacker keeps. Change the password from a device you trust, then work down this list.",
 body="""An email account is the master key to everything else: password resets for banking, social accounts and shopping all arrive there. If someone else has it, they can take the rest one reset at a time. The order below matters more than the speed.

## First: change the password from a device you trust

Use a computer you control, not the phone if you are unsure how the account was accessed. Change the password, then change it again if the first change did not log other sessions out. Choose a password you have never used anywhere.

## Second: end the other sessions

Changing a password does not always end an active session. In Gmail, scroll to the bottom of the inbox and use Details under Last account activity to see open sessions and sign them out. In Outlook, use the security page to sign out everywhere. Do this before anything else, or the attacker simply stays logged in.

## Third: check the recovery settings

Look at the recovery email and phone number on the account, and at any forwarding rule or filter. Attackers add a forwarding address so they keep reading your mail after you change the password, and a filter that hides their password-reset emails from you. Delete anything you did not create.

## Fourth: check the app passwords

An old app password or an OAuth app with access survives a password change. Revoke every app you do not recognise, then re-authorise the ones you actually use.

## Fifth: tell the accounts that depend on it

Bank, social, shopping and work accounts that use this address for resets are the real target. Change those passwords too, starting with anything that holds money, and turn on two-factor authentication with an app rather than SMS where it is offered.

## Then look at what they did

Check sent mail, deleted mail and the account's login history. Look for password-reset emails from other services, which tell you what they tried to take. If money moved, call the bank: a phone call is faster than any form.

## Afterwards

Assume the address is on a list. Expect more phishing aimed at you personally, written in your own style. And keep the two-factor authentication on: it is the difference between a bad afternoon and a lost account.""",
 sections=["security", "howto"]),
]

path = os.environ.get("POSTS_PATH", "data/posts.json")
posts = json.load(open(path, encoding="utf-8"))
have = {p["slug"] for p in posts}
added = [p for p in NEW if p["slug"] not in have]
posts.extend(added)
json.dump(posts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total", len(posts))
