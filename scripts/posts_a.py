POSTS = [
dict(slug="phone-battery-health", category="How-to", image="img-phone-battery",
 title="How to Check Your Phone's Battery Health Before It Fails",
 excerpt="Lithium batteries age quietly. Here is how to read the health number your phone already tracks, and what to do when it drops.",
 body="""A phone battery does not fail suddenly. It loses capacity slowly, a few percent a year, and the loss hides inside a device that still switches on. By the time you notice, you are often down to two charges a day and blaming an app that is not the problem.

Most phones will tell you the real number if you know where to look.

## On iPhone

Open Settings, then Battery, then Battery Health and Charging. The screen shows Maximum Capacity, a percentage of the battery's original capacity, plus a note on whether the battery supports normal peak performance. Above 80 percent is healthy. Between 80 and 90 with normal performance is ageing but usable. Under 80 percent, or any message about unexpected shutdowns, is the point where a replacement is worth pricing.

## On Android

There is no single standard screen. Samsung phones show battery status under Settings, then Battery and device care, then Battery. Many other brands expose it in Settings, then Battery, sometimes inside an information or diagnostics menu. If your phone does not show it, a diagnostics app that reads the system battery interface can report design capacity against current capacity, which is the same figure.

## What actually wears a battery out

- Heat, more than anything else. Charging under a pillow, in direct sun, or while gaming on a hot day does more damage than a year of ordinary use.
- Sitting at 100 percent for hours. Long overnight charges on a phone that stays plugged in all day are harder on the cell than short top-ups.
- Deep discharges. Running to zero every day is worse than charging whenever you are near a cable.
- Fast charging is fine. The phone manages the current. The heat it produces is the part that matters.

## When to replace instead of upgrade

A new battery is a small fraction of the cost of a new phone, and it restores most of the original runtime. If the screen, cameras and software support are still good, replacing the battery is usually the better spend. If the phone no longer receives security updates, the battery is the smaller problem.

One practical habit: check the number once a year, write it down, and compare. A battery that dropped ten points in twelve months is telling you something about how the phone is being charged."""),

dict(slug="email-phishing-signs", category="Security", image="img-phishing",
 title="Seven Signs an Email Is a Phishing Attempt",
 excerpt="Most phishing mail is not badly written any more. These are the tells that still work, in the order they are worth checking.",
 body="""Phishing used to be easy to spot: bad grammar, strange fonts, a prince with a fortune. Modern phishing is written by professionals, often in perfect English, often with your real name and your real employer. The tells have moved from the writing to the plumbing.

Here is what is worth checking, in order.

## 1. The actual sender address

Display names are free to set. Anyone can appear as "PayPal Support". Open the full header and read the address after the at sign. Look at the domain carefully, character by character: a hyphen added, a letter swapped for a similar-looking one, a different ending.

## 2. Where the links really go

Hover, or long-press on a phone, and read the destination. The visible text of a link and its destination are unrelated. A link that shows your bank's name but points at a numbered address on a domain you do not recognise is the whole attack.

## 3. A request to move the conversation

"We have moved to WhatsApp for this invoice." "Please reply to this other address." Moving you to a channel with no company records is the goal, not an inconvenience.

## 4. Urgency attached to money or access

Your account will be closed today. The payment must go out before noon. Urgency is the pressure that makes people skip the checks above. Real institutions give you days, and they never ask for a password, a code or a card number by email.

## 5. A login page reached from an email

If an email leads you to a sign-in form, do not use it. Close it and open the site by typing the address yourself. If the message was genuine, the notification will still be waiting inside your account.

## 6. Unexpected attachments

An invoice you did not request, a delivery note for a parcel you are not expecting, a "scanned document" that needs a password to open. Password-protected archives exist to get past security scanners.

## 7. A code you did not ask for

If a verification code arrives with no sign-in from you, someone has your password and is trying to get past the second step. Do not enter it, do not share it, and change that password now.

## What to do when you are unsure

Do not reply, do not click, and do not forward the message to colleagues to ask. Report it through your mail client's report button and delete it. If it claims to be from a company you use, open that company's site directly and check your account there. Two minutes of that beats an hour of cleaning up after a mistake."""),

dict(slug="passkeys-explained", category="Security", image="img-passkeys",
 title="Passkeys Explained: Should You Replace Your Passwords?",
 excerpt="Passkeys remove the thing attackers steal most: the password itself. Here is how they work and where they still leave you exposed.",
 body="""A password is a secret you send to a server every time you log in. That design has a permanent weakness: anything you send can be captured, reused or guessed. A passkey replaces it with a pair of cryptographic keys, one kept on your device and one held by the service. The key that stays on your device never leaves it.

## What logging in looks like

You enter your username, then approve a prompt with your face, fingerprint or device PIN. There is no password to type and no code to read out. The site receives a signature that proves you hold the private key, and nothing reusable.

## Why this matters more than it sounds

- There is no password to phish. A fake login page gets a signature for that one session at best, and usually nothing at all, because the browser checks which site is asking.
- There is no password database to leak. If the service is breached, your key material was never on their side.
- There is no reuse problem. Every service has its own key pair, so one breach cannot unlock the rest.

## The catch nobody mentions enough

Your passkeys live in a keychain: iCloud Keychain, Google Password Manager, a password manager that supports them, or a hardware key. That keychain becomes the account you most need to protect, because it holds the ability to sign in everywhere. Turn on two-step verification for the keychain account itself, and keep recovery codes somewhere offline.

Passkeys are also tied to the ecosystem that stores them. Moving from one phone platform to another can mean re-enrolling some passkeys, though the major platforms now support importing and exporting them in some form.

## Should you switch now

Switch on passkeys for the accounts that matter first: your main email, your password manager, your bank, your main social accounts. Keep a password as a fallback where the service offers one, and keep it long and unique.

Do not switch everything on day one. Start with one account, use it for a week, and notice how often you actually need the fallback. Most people find they never do.

## What passkeys do not fix

They do not stop a scammer who has convinced you to approve a login on your own device, and they do not protect an account where the recovery email is already compromised. They close the biggest door, not every window."""),

dict(slug="laptop-fan-noise", category="Hardware", image="img-laptop-heat",
 title="Why Your Laptop Fan Is Loud, and What Actually Helps",
 excerpt="A loud fan is a symptom, not a fault. These are the causes in order of how often they are the real one, and the fixes that work.",
 body="""A laptop fan spins up because the machine is producing more heat than it can move away quietly. The fan is doing its job. The question is what is generating the heat, and whether the cooling path is still working.

## Start with what is running

Open the task manager or activity monitor and sort by processor use. One browser tab running a heavy web app, a game launcher updating in the background, or a cloud sync client re-indexing a large folder can hold a processor near full load for hours. If one process is consistently at the top, close it and listen again.

Browser tabs are the most common culprit. Video calls, dashboards that refresh every few seconds and pages with animated ads all keep a core busy. Extensions that run on every page add up.

## Then check the cooling path

Dust is the second most common cause, especially on a laptop that is a year or more old. Dust mats the fins of the heatsink and blocks the exhaust. On most models the bottom panel comes off with a few screws, and a can of compressed air, used in short bursts while holding the fan still, clears a surprising amount.

Two more physical problems matter as much as dust:

- Soft surfaces. A duvet or a cushion blocks the intake and the machine recirculates its own hot air. A hard flat surface, or a cheap stand that lifts the rear edge, changes temperatures more than people expect.
- A worn thermal pad or dried thermal paste. This is the fix for a laptop that runs hot at idle after cleaning. It requires opening the heatsink, so it is a job to do carefully or hand to a shop.

## Settings worth changing

Most laptops ship with an aggressive performance profile. Setting the power mode to balanced, or to the manufacturer's quiet profile, drops peak clocks and temperatures with a small cost in speed. On a desktop operating system, limiting the maximum processor state to around 95 percent removes the last few degrees at almost no visible cost.

Undervolting, where the software is supported, lowers voltage at the same clock speed and can cut both heat and fan noise. It is not available on every machine, and it is a change to make one step at a time.

## When it is genuinely a fault

A fan that roars within seconds of switching on, a machine that throttles to unusable speeds on light work, or a chassis that is hot to the touch at idle points at a hardware problem: a failed fan bearing, a heatsink that has come loose, or a blocked vent. Those need a repair, not a setting.

## The honest summary

Clean the vents, lift the laptop off soft surfaces, find the process that is actually working, and pick a quieter power profile. In that order, those four steps solve most loud-fan complaints without opening anything."""),

dict(slug="android-storage-space", category="How-to", image="img-android-space",
 title="Free Up Space on Android Without Deleting Your Photos",
 excerpt="The storage screen says you are full, but most of the space is not where you think. A practical order of operations.",
 body="""When an Android phone reports that storage is full, the reflex is to delete photos. That is usually the wrong first move: photos are the thing you cannot get back, and they are often not the biggest consumer.

## Read the storage screen properly

Open Settings, then Storage. The breakdown tells you where the space went: apps, images, video, audio, documents, and system. Look at the two largest categories before deleting anything.

## Apps, and the data behind them

Apps are usually the largest block, and most of it is not the app itself. It is cache, downloads and offline copies. For each large app, open its storage page from the same screen and clear the cache first. Clearing cache is safe. Clearing data resets the app, so do that only for apps where you can sign in again without losing anything.

Messaging apps are the worst offenders. A chat app holding years of photos and videos can be several gigabytes. Most of them have a setting to keep media for a limited period, or to download media only when you open a chat. Turning that on stops the growth without deleting anything you already have.

## Photos, but in the right order

Before deleting any photo, confirm that a backup exists and that it is complete. Open your cloud photo service, check the last backup date, and open a few recent photos to confirm they are really there. Only then use the phone's own tool for removing local copies of backed-up media, which keeps the photo in the cloud and frees the space on the device.

## The quiet space eaters

- Downloads. Files saved from browsers, messaging apps and email pile up in a Downloads folder nobody opens.
- Offline maps and offline music or video libraries.
- Games with large asset packs, especially ones you have not opened in months.
- Duplicate files created by messaging apps that save every received image to the gallery.
- WhatsApp and Telegram media folders, which often survive the app's own cleanup settings.

## The last resort

If you are still full, uninstall apps you have not used in three months rather than hunting for small files. Reinstalling later takes a minute, and each one can free hundreds of megabytes.

## A habit that stops it coming back

Turn on automatic backup for photos, set messaging apps to keep media for a limited time, and clear the downloads folder once a month. That combination keeps most phones from ever reaching the full-storage screen again."""),

dict(slug="two-factor-authentication", category="Security", image="img-2fa",
 title="Two-Factor Authentication: App, SMS or Security Key?",
 excerpt="All second factors are better than none, but they are not equal. What each one actually protects against.",
 body="""A second factor is a second proof that you are you. A password proves something you know. The second factor proves something you have: a phone, an app, or a physical key. The differences between those options decide what an attacker can still do.

## SMS codes

The code arrives as a text message. It is the easiest to set up and the weakest of the three. The known attacks are real: SIM swapping, where someone convinces a carrier to move your number to their SIM, and interception on older mobile networks. Carriers have tightened this, and it still happens.

Use SMS where it is the only option, and set a carrier PIN or account lock if your operator offers one. Do not use SMS for your main email account if an app is available.

## Authenticator apps

An app generates a six-digit code that changes every thirty seconds, derived from a shared secret. Nothing travels over the network, so there is nothing to intercept. This is the sensible default, and it is what most people should use.

The important detail is the backup. When you enrol, the service shows recovery codes. Save them somewhere that is not the phone: printed, in a password manager, or in an encrypted file. Losing the phone without those codes is how people lose accounts permanently.

## Security keys and passkeys

A hardware key is a small device you plug in or tap. It cannot be phished, because the browser checks the site's real address before signing anything. Passkeys stored in a device keychain give a similar protection without extra hardware.

This is the strongest option and the right one for your main email, your password manager and anything that can reset other accounts.

## Recovery is the weak point

Most account takeovers do not break the second factor. They attack the recovery path: an old phone number still on the account, a recovery email nobody monitors, or a support agent convinced by enough personal details. Go through the recovery settings on your important accounts once a year, remove numbers and addresses you no longer control, and check which devices are still signed in.

## What to do this week

- Turn on app-based two-factor for your main email, your bank and your social accounts.
- Save the recovery codes outside the phone.
- Remove old phone numbers from recovery settings.
- If you have a hardware key, register two: one to use and one stored somewhere safe.

That is a couple of hours of work that closes the door most attacks use."""),

dict(slug="spot-ai-generated-images", category="AI", image="img-ai-images",
 title="How to Tell Whether an Image Was Made by AI",
 excerpt="Generators have closed most of the obvious gaps. What is left are physics, text and consistency, and none of them is proof on its own.",
 body="""The old tells are gone. Hands with six fingers, melted ears and smeared backgrounds were artifacts of weaker models. Current generators get faces and hands right most of the time, so judging by overall polish no longer works.

What is left is a set of checks that still catch a lot of generated images, and a set of reasons no single check proves anything.

## Look at text in the image

Generators struggle with long strings of text, especially small print. Signs, labels, book spines, screen content and clothing prints are worth zooming into. Misspelled words, letters that turn into shapes, and text that is plausible at a glance but meaningless when read closely are strong signals.

## Check the physics

- Reflections. Look at a mirror, a window or a pair of sunglasses and trace what should be reflected. Generators often put the wrong scene in the reflection, or none.
- Shadows. A single light source gives one consistent shadow direction. Two shadows pointing different ways, or a shadow with no object, is a tell.
- Hands holding objects. Count the fingers, then look at how the object meets the hand. Objects often float slightly, bend, or pass through fingers.
- Background continuity. Railings that stop mid-air, straps that merge into clothing, chairs with an extra leg.

## Check consistency across a set

If an account posts several images of the same person or product, compare details: jewellery, tattoos, logos, the pattern on a shirt. Generators do not keep small details consistent unless the workflow is deliberately built to.

## Metadata is a weak signal

Many cameras and phones embed capture information in the file, and many social platforms strip it on upload. The absence of metadata proves nothing; its presence is also easy to fake. Treat it as one clue among several.

## Detection tools are directional, not decisive

Automated detectors exist and they are useful for triage on a large set of images. On a single image they are unreliable in both directions, and they are known to misjudge real photographs. Never present a detector's verdict as the finding.

## The practical rule

Ask what the image is being used to prove. If it is being used as evidence of something that matters, a purchase, a person's presence somewhere, a news event, treat the image as unverified until a second independent source confirms the same fact. That habit catches generated images, staged photos and old photos reused out of context, which is the same problem wearing a different coat."""),

dict(slug="refurbished-laptop-checklist", category="Buying", image="img-refurb",
 title="Buying a Refurbished Laptop: What to Check First",
 excerpt="A refurbished machine can be the best value in computing, or a two-year-old battery in a new-looking shell. The difference is a short checklist.",
 body="""Refurbished laptops sell for a fraction of new prices, and the good ones are genuinely good: a machine returned within its return window, checked, cleaned and resold. The bad ones are older stock with a fresh keyboard cover. The difference is checkable before you pay.

## Know what the grade means

Sellers use grades loosely. Cosmetic grade describes the outside, not the inside. A machine graded as cosmetically rough can be mechanically perfect, and a cosmetically perfect one can have a worn battery. Ask specifically about the battery, the screen and the warranty, not the grade label.

## The five questions to ask before buying

- What is the battery cycle count or health percentage? A battery with hundreds of cycles will need replacing soon. Ask for the number, not an assurance.
- Is the screen original, and are there dead pixels or pressure marks? Ask for a photo of a white screen.
- What is the exact processor and how much memory does it have, soldered or upgradeable? Many thin laptops cannot be upgraded later.
- What does the warranty cover and who performs the repair? A 90-day return window from the seller is worth more than a manufacturer warranty that excludes refurbished units.
- Does it come with the original charger? Third-party chargers are a common corner cut.

## Check the ports and the keyboard

On arrival, test every port: each USB, the video output, the audio jack, the card reader. Type on every key and test the trackpad across its whole surface. Run a video for twenty minutes and listen for fan noise and coil whine. These checks catch most shipping damage within the return window.

## Check the storage health

On Windows, a disk health tool reads the drive's remaining life and total data written. On a Mac, the drive's SMART status is in the system report. A drive near the end of its rated writes is a failure waiting to happen, and it is cheap to replace before it takes your files with it.

## Check the software situation

Confirm the machine can still receive security updates. A laptop that is out of support is a security problem no matter how good the hardware is. Check the operating system's support list for that model's generation, and check whether the manufacturer still publishes drivers for it.

## When refurbished is the wrong choice

If you need a specific new feature, if the machine must last five years, or if the discount is under about a fifth of the new price, buy new or wait. Refurbished makes sense when the hardware generation is one or two behind and the price gap is large."""),

dict(slug="mesh-wifi-guide", category="Networking", image="img-mesh-wifi",
 title="Mesh Wi-Fi or One Router: Which Do You Actually Need?",
 excerpt="Mesh systems are sold as the answer to bad Wi-Fi. Often the answer is placement, a cable, or a cheaper access point.",
 body="""A mesh system is several units that cooperate to cover a space as one network, handing devices between them as you move. It solves a real problem: a single router cannot cover a large or awkwardly shaped home, and its signal degrades with distance and walls.

It is also sold to a lot of people whose actual problem is something else.

## Diagnose before you buy

Walk through the house with a phone and note where the signal drops. Then answer three questions:

- Where does the internet enter the house, and where is the router now? A router in a cupboard, behind a television or on the floor is losing most of its range before the signal leaves the room.
- How many walls and what are they made of? Brick, concrete and foil-backed insulation absorb far more than plasterboard. A metal mesh in a wall can kill a signal outright.
- Is the slow spot far away, or on the other side of one thick wall? One thick wall is a placement problem. A whole far wing is a coverage problem.

## The cheap fixes first

Move the router. Higher, in the open, away from metal and away from the kitchen. Point its antennas sensibly: one vertical, one at an angle. If the router is old, replacing it with a current model may fix the problem for less than a mesh kit.

If one room needs a reliable connection and you can run a cable, do it. A cable to a cheap access point in that room beats any wireless system, every time.

## When mesh is the right answer

- The house is large, or spread over several floors, and no single position covers it.
- You cannot run cables, and the walls are hostile to a single router's signal.
- You want one network name and seamless handoff between rooms, which matters for calls that continue as you walk.

## What to look for in a mesh kit

- Ethernet ports on each unit. Wireless backhaul between units halves the throughput at each hop; a wired connection between them restores it.
- Wi-Fi 6 or newer on every unit. A cheap kit with one fast node and two slow ones does not deliver what the box promises.
- Enough units for the size, and the option to add one later. Two units cover most apartments; three or four suit a house.
- A brand that still issues firmware updates. Mesh systems are routers; an unpatched one is a security hole on your network.

## The honest summary

Fix placement first. If one room is the problem and you can run a cable, use it. Buy mesh when the building, not the router, is the limitation."""),

dict(slug="gmail-storage-cleanup", category="How-to", image="img-email-storage",
 title="Clear Gmail Storage Without Losing Anything",
 excerpt="Gmail storage is shared with Drive and Photos, and attachments are the bulk of it. A search-first approach that is safe.",
 body="""Gmail's storage limit is not a mailbox limit. It is one pool shared with Google Drive and Google Photos, which is why deleting a few emails sometimes frees almost nothing and why the real fix is often in a different product.

## Find out what is actually full

Open the storage page in your Google account settings. It breaks usage into Drive, Gmail and Photos. If Gmail is the small slice, cleaning email will not help much.

## Sort by size, not by date

The search operators do most of the work:

- `larger:10M` finds messages over ten megabytes, almost always attachments.
- `has:attachment larger:5M older_than:2y` finds old heavy attachments, which is where the space actually is.
- `category:promotions older_than:1y` finds marketing mail you have not read in a year.
- `from:notifications@ has:attachment` style searches find automated mail that piles up quietly.

Delete in batches, then empty the trash. In Gmail, deleted messages stay recoverable for thirty days, so check the trash view before emptying it.

## Be careful with the two buttons that look helpful

"Delete all" on a filtered search is permanent for messages already in the trash, and the trash empties itself. Review the first page of results before confirming a bulk delete.

## Photos is usually the real answer

If Photos is the largest block, the fix is not deleting pictures. Google Photos storage counts original-quality uploads. Options that keep the photos: check whether your uploads are set to a storage-saving quality, remove only videos, or export older years to a local drive and delete them from the account. Export first, verify the files open, then delete.

## Drive is the quiet one

Shared files, old phone backups and files shared with you all count against your quota in some configurations. Sort Drive by size and look for anything in the tens of gigabytes: phone backups and old video projects are the usual culprits.

## A routine that keeps it clear

Once a month, run the large-attachment search, clear the promotions tab, and empty the trash. Ten minutes a month avoids the panic when the account stops receiving mail.

## If you are already over the limit

You can still receive mail for a while, and you can still download and delete. Work from largest to smallest: attachments over ten megabytes first, then old promotional mail, then Drive files. Most accounts recover several gigabytes in one sitting."""),
]
