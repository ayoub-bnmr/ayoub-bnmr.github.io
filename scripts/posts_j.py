import json

NEW = [
dict(slug="battery-calibration-myth", category="Phones", image="img-battery-calibration",
 title="Do You Still Need to Calibrate a Phone Battery?",
 excerpt="Draining to zero and charging to full was advice for old batteries. On a modern phone it does the opposite of what you want.",
 body="""The advice to fully drain a battery and charge it to full comes from nickel batteries, which are no longer used. A modern phone has a lithium battery, and the old ritual does not restore capacity.

## What calibration actually does

Nothing to the battery. What it does is reset the phone's estimate of how much charge is left, which helps when the percentage drops from 30 to 5 in a minute. That is a display problem, not a battery problem, and it happens rarely.

## What wears a lithium battery

- Heat, more than anything: charging under a pillow, in the sun, or while gaming.
- Sitting at 100 percent for hours on a charger.
- Deep discharges, day after day.

So the habit worth keeping is the opposite of the old one: charge in small top-ups, avoid heat, and do not chase a full charge every night.

## When the percentage is genuinely wrong

If the phone shuts down at 15 percent or jumps from 40 to 0, one full cycle, charge to 100 and let it run to shutdown once, can reset the estimate. Once. Doing it monthly is the myth coming back.

## The number that matters

Battery health, in Settings, is the figure that tells you whether the battery is worn. A health figure in the low 80s with a phone that needs two charges a day is a battery replacement conversation, not a calibration one.""",
 sections=["phones", "howto"]),

dict(slug="iphone-storage-full-nothing-to-delete", category="Phones", image="img-iphone-storage",
 title="iPhone Storage Full but Nothing to Delete: Where It Goes",
 excerpt="When the storage list shows nothing big, the space is in system data, messages attachments and photo caches.",
 body="""An iPhone can report it is full while the app list shows nothing obvious to remove. The space is usually in three places that are not apps.

## System data

Settings, General, iPhone Storage, then look at the bar at the top. System data is everything iOS keeps: caches, logs, temporary files, and the residue of updates. It shrinks on its own, but not always quickly. A restart, then leaving the phone plugged in and idle overnight, clears a good part of it.

## Messages

Settings, General, iPhone Storage, Messages shows how much the attachments take. Videos received in group chats are the usual culprit. In Settings, Messages, Keep Messages, choose one year instead of forever, and old attachments go.

## Photos, without deleting photos

If iCloud Photos is on with optimise storage, the phone keeps small versions and the originals stay in the cloud. If that setting is off, every photo is on the phone. Turning it on frees space without deleting anything.

## The last resort that is not a reset

Delete and reinstall the largest apps one at a time. An app's cache does not always clear on update, but a fresh install starts clean, and the data comes back from the account.""",
 sections=["phones", "howto"]),

dict(slug="file-explorer-slow-windows-11", category="Computers", image="img-explorer-slow",
 title="Windows 11 File Explorer Is Slow: Four Fixes",
 excerpt="A folder that takes seconds to open is usually thumbnails, a network location that is offline, or Quick Access remembering too much.",
 body="""File Explorer does not need to be slow. When it is, the cause is usually one of four things and all of them are settings.

## 1. Quick Access

Explorer opens on Quick Access and rebuilds recent files and frequent folders every time. In Folder Options, set "Open File Explorer to: This PC", and clear the recent files list. The delay disappears on most machines.

## 2. A dead network location

A mapped drive or a shortcut to a network folder that is no longer reachable makes Explorer wait for a timeout before it shows anything. Disconnect the mapped drive, or remove the shortcut, and the folder opens instantly again.

## 3. Thumbnails

A folder of large photos or videos makes Explorer generate previews. In Folder Options, View, tick "Always show icons, never thumbnails" for the folders that are slow. The trade is real: no previews, much faster.

## 4. The index

Search inside folders depends on the Windows index. If the index is rebuilding, or the folder is on a drive that is not indexed, the search box hangs. Let the index finish, or exclude the folder from search.

## If it is still slow

Check the disk in Task Manager. Explorer waiting on a failing drive looks exactly like Explorer being badly designed, and only one of those is fixable in settings.""",
 sections=["computers", "howto"]),

dict(slug="laptop-fan-loud", category="Computers", image="img-fan-loud",
 title="Why Your Laptop Fan Is Loud, and How to Quiet It",
 excerpt="A fan that runs at full speed on an idle laptop is moving heat that should not be there. Three causes, in order.",
 body="""A laptop fan is loud because it is working. The question is why it needs to work when you are doing nothing.

## Dust

The most common cause, and the cheapest fix. Dust compacts on the fins of the heatsink and blocks the air. If the laptop is more than two years old and has never been opened, this is the first suspect. Compressed air through the vents, or a proper clean if you are comfortable opening it.

## Something is running

Open Task Manager and sort by CPU. A browser tab with a video, an antivirus scan, a background update, or a game launcher left open keeps a core busy and the fan follows. This is the cause when the fan is loud in bursts rather than constantly.

## The surface and the vents

A laptop on a bed or a cushion blocks its own intake. On a hard surface, with the vents clear, the same work runs cooler and quieter. A stand that raises the back helps more than a cooling pad with fans.

## When it is the thermal paste

If the fan runs at full speed on an idle machine with clean vents and nothing in Task Manager, the thermal paste between the processor and the heatsink has dried out. Replacing it is a repair shop job on most laptops, and it is the difference between a machine that screams and one that does not.""",
 sections=["computers", "howto"]),

dict(slug="laptop-battery-not-charging", category="Computers", image="img-battery-nocharge",
 title="Laptop Plugged In but Not Charging: What to Check",
 excerpt="A laptop that runs on the adapter but will not charge is usually the adapter, the port, or a battery setting.",
 body="""There are two different failures here, and they point at different parts: the laptop runs but the battery percentage does not move, or the laptop does not run at all on the adapter.

## If it runs but does not charge

- **A battery health setting.** Many laptops stop charging at 60 or 80 percent to protect the battery. Check the maker's power app before anything else.
- **The adapter is too weak.** A phone charger or a smaller laptop charger will run the machine but not charge it. Use the one that came with it.
- **The port or the cable.** A damaged cable can pass enough current to run and not enough to charge. Try another cable of the same rating.

## If it does not run at all

The adapter, the cable, or the port. Test the adapter on another device if you can, and look inside the port for lint or a bent pin. A USB-C port that wiggles has a mechanical fault, and no setting fixes it.

## The battery itself

A battery that reports zero and does not charge after an hour on the correct adapter is finished or disconnected. On a laptop with an easily removed battery, reseating it is worth one try.

## Do not ignore swelling

A battery that bulges is a fire risk. Stop using the laptop, do not charge it, and have the battery replaced.""",
 sections=["computers", "howto"]),

dict(slug="whatsapp-backup-not-working", category="Apps", image="img-whatsapp-backup",
 title="WhatsApp Backup Not Working: Fix It Before You Lose the Chats",
 excerpt="A backup that fails quietly for months is the usual way people lose years of messages. Check the date, then these causes.",
 body="""WhatsApp shows the date of the last backup at the bottom of the chat list. If that date is months old, the backup has been failing and nobody noticed.

## Check the basics first

Open Settings, Chats, Chat backup, and read the last backup date and the size. Then check that the account it backs up to (Google Drive on Android, iCloud on iPhone) has space. A full cloud account is the most common cause and it fails without a loud error.

## On Android

- The Google account must be the same one, and Drive must have room.
- Backups are set to Wi-Fi only by default; if you are never on Wi-Fi at the backup hour, nothing happens.
- If the backup is set to "Never" instead of daily or weekly, it only runs when you tap it.

## On iPhone

- iCloud must have space, and the phone must be on Wi-Fi and charging for the automatic backup.
- If iCloud Photos is filling the account, the WhatsApp backup is the one that fails.

## The habit that saves you

Open the backup screen once a month and tap Back Up Now. A backup you have not seen succeed is not a backup, and the day you need it is the day you cannot fix it.""",
 sections=["apps", "howto"]),

dict(slug="instagram-two-factor-lost-phone", category="Security & Privacy", image="img-instagram-2fa",
 title="Instagram Two-Factor with a Lost Phone: The Recovery Route",
 excerpt="Instagram recovery works through the app, the backup codes, or a trusted device. Here is the order to try.",
 body="""Instagram is harder to recover than email, because it has no support line and no human to call. The routes that work are the ones set up in advance, and there are three.

## 1. Backup codes

If you saved the codes when you turned two-factor on, one of them logs you in. In the app: Settings, Security, Two-factor authentication, Recovery codes.

## 2. A device that is still signed in

An old phone, a tablet, or a browser session. From there, go to Settings, Security, Two-factor authentication, and add the new phone before logging out of anything.

## 3. The login help flow

On the login screen, "Forgot password", then "Try another way". Instagram will offer the email on the account, a text to the old number if it is still active, or a video selfie check for some accounts. The video check exists and it works, but it takes days.

## What does not work

Paying a service that promises recovery, and messaging accounts that claim to have an insider. Both are scams aimed at people who are locked out.

## Afterwards

Turn on two-factor with an authenticator app rather than SMS, save the recovery codes off the phone, and add the account to a second device you control.""",
 sections=["security", "howto"]),

dict(slug="router-reboot-vs-reset", category="Internet", image="img-router-reset",
 title="Reboot or Reset? What Each One Does to Your Router",
 excerpt="One takes thirty seconds and fixes most problems. The other erases your settings. Know which button you are pressing.",
 body="""The two words sound interchangeable and are not. One is a fix you can do any day; the other is a rebuild you should only do when you have the details to rebuild.

## Reboot: unplug, wait, plug in

This clears memory, restarts the connection to the provider, and reapplies the settings that are already saved. It fixes a surprising number of problems: slow speeds, devices that will not connect, a network that disappeared from the list.

## Reset: the pinhole

Holding the reset button for ten seconds erases the router's configuration: the Wi-Fi name and password, the provider settings, any port forwarding, any parental rules. After a reset the router is as it came out of the box, and it may not connect to the internet at all until the provider details are entered again.

## When a reset is the right answer

- You bought the router second-hand and do not know its password.
- The admin password is lost and nothing else works.
- The settings are so tangled that starting over is faster.

## Before you reset, write down

The provider's connection details if they are not automatic, the Wi-Fi name and password you want, and any device that needed a special rule. Five minutes of notes saves an evening.""",
 sections=["internet", "howto"]),

dict(slug="phone-slow-after-update", category="Phones", image="img-phone-slow-update",
 title="Phone Slow After an Update: Give It a Day, Then Do This",
 excerpt="A major update re-indexes and re-optimises in the background for a day or two. After that, these steps help.",
 body="""The week after a system update is a bad time to judge a phone's speed. The phone is rebuilding search indexes, recompiling apps, and re-learning your battery habits, and all of it competes with what you are doing.

## The first 48 hours

Leave the phone plugged in overnight, on Wi-Fi, with the screen off. Most of the background work finishes then. Judging speed before that is judging a phone in the middle of moving house.

## After that

- **Restart it.** An update that half-applied leaves services in a slow state until the next boot.
- **Update the apps.** Apps built for the previous version run badly on the new one until they are updated.
- **Clear the cache of the app that is slow**, not the whole phone.
- **Check storage.** An update needs room, and a phone left with almost none runs badly everywhere.

## When it is genuinely worse

Some updates do slow older phones, and the honest options are few: wait for the next update, which often fixes it, or roll back if the maker allows it. A factory reset sometimes helps and sometimes does not; it is worth trying only after the steps above.""",
 sections=["phones", "howto"]),

dict(slug="external-drive-not-recognised", category="Computers", image="img-external-drive",
 title="External Hard Drive Not Recognised: What to Try Before Panicking",
 excerpt="Most unrecognised drives are a cable, a port, or a partition Windows cannot read. Your files are usually still there.",
 body="""A drive that does not appear is not necessarily a drive that has failed. Work through this in order, and stop when it appears.

## 1. The cable and the port

The most common cause. Try another cable, then another port, then another computer. A drive that works on the second computer has a port or cable problem, not a drive problem.

## 2. Does it spin or light up?

A drive that is completely silent and dark is not getting power. A 3.5-inch desktop drive needs its own power supply; a laptop drive may need a powered USB hub if the port cannot deliver enough.

## 3. It appears in Disk Management but not in Explorer

Open Disk Management. If the drive shows there with no letter, assign one. If it shows as unallocated, the partition table is damaged; the data may still be recoverable, but do not format it to "fix" it.

## 4. It is a Mac drive

A drive formatted for macOS may not be readable on Windows without extra software. The drive is fine; the format is the problem.

## 5. Clicking or beeping

Stop. A drive that clicks is failing mechanically, and every further attempt makes recovery harder. Power it off and take it to a recovery service if the data matters.""",
 sections=["computers", "howto"]),

dict(slug="gmail-storage-full-fix", category="Apps", image="img-gmail-storage",
 title="Gmail Says Storage Is Full: Free It Without Deleting Mail You Need",
 excerpt="Fifteen gigabytes is shared between Gmail, Drive and Photos. The biggest win is usually not in the inbox.",
 body="""Google gives one pool of storage to Gmail, Drive and Photos, and when it fills, Gmail stops receiving mail. The space is rarely all in your inbox.

## Find where it went

Open one.google.com/storage. It shows the split between Drive, Gmail and Photos. Look at that before deleting anything, because the biggest block is usually Photos.

## Photos

Photos backed up at original quality are the usual reason. Deleting from Photos deletes the photo everywhere, so instead check for the obvious: videos, screenshots, and duplicates. Google Photos has a tool that finds blurry photos, screenshots and large videos.

## Drive

Look for shared files that count against your quota, and for old versions of large documents. Emptying the trash in Drive is a separate step and people forget it.

## Gmail

Search by size with `larger:10M`, and by sender with `from:`. Delete the attachments you no longer need, then empty the trash. A search for `has:attachment larger:5M` in a few minutes usually finds the space.

## The one setting worth changing

In Gmail, Storage, you can choose which messages to keep offline. It does not free cloud space, but it stops the phone from filling up with mail it does not need.""",
 sections=["apps", "howto"]),

dict(slug="google-photos-free-backup", category="Apps", image="img-photos-backup",
 title="Backing Up Photos for Free: What Google Still Gives You",
 excerpt="Free unlimited storage ended years ago. Here is what the free tier covers now, and the options that cost nothing.",
 body="""Google stopped offering free unlimited photo storage, and the change caught people years later when their account filled up. What is still free is a smaller allowance shared with Gmail and Drive.

## What counts

Photos uploaded at original quality count against your quota. Photos uploaded at the reduced "storage saver" quality also count now, at a smaller size. Nothing is unlimited any more.

## The free options that actually work

- **Your own computer.** Copy the photo folder over a cable once a month. Free, complete, and nobody can change the terms.
- **An external drive**, kept somewhere other than next to the laptop.
- **A second free account** is not a backup plan; it is the same risk with another password.

## What to do with what is already uploaded

Check one.google.com/storage, and sort Photos by size. Videos are the bulk. Deleting the ones you have copies of elsewhere is the fastest way back under the limit.

## The habit

Two copies, in two places, one of them not a cloud account you do not control. That is the whole rule, and it costs nothing.""",
 sections=["apps", "howto"]),

dict(slug="bluetooth-speaker-not-connecting", category="Gadgets", image="img-bt-speaker",
 title="Bluetooth Speaker Won't Connect: The Order to Try",
 excerpt="Speakers hold on to old pairings. Clearing them from both sides fixes more cases than any app.",
 body="""A Bluetooth speaker that refuses to connect is usually remembering something you have forgotten.

## 1. Is it in pairing mode?

A speaker connects automatically to the last device. To pair a new one you usually hold the Bluetooth button until a light flashes, and the speaker has to not be connected to anything else. If the old phone is in the room, turn its Bluetooth off first.

## 2. Forget it on both sides

On the phone: Bluetooth settings, the speaker, Forget. On the speaker: most have a reset, often holding two buttons for a few seconds. Then pair again as if it were new.

## 3. Check what it is connected to

A speaker that connects and plays nothing is usually connected to another device in the house, a tablet or a laptop that grabbed it first. Check the other devices before blaming the speaker.

## 4. Distance and obstacles

Bluetooth is line of sight in practice. A speaker behind a wall or in another room drops in and out, and the fix is position, not settings.

## 5. When it is the speaker

If two phones cannot connect and a reset does not help, the speaker's radio or battery is failing. That is a hardware answer, and no app fixes it.""",
 sections=["gadgets", "howto"]),

dict(slug="phone-screen-repair-or-replace", category="Gadgets", image="img-screen-repair",
 title="Cracked Screen: Repair or Replace the Phone?",
 excerpt="The decision is arithmetic, not sentiment: what the repair costs against what the phone is still worth to you.",
 body="""A cracked screen is the most common phone repair, and the decision is easier than it feels when you put three numbers next to each other.

## The three numbers

- What the repair costs where you are.
- What a comparable new phone costs.
- How long the phone will still receive security updates.

If the repair is a small share of a new phone and the phone still gets updates, repair. If the repair approaches the price of a new phone, or the phone stopped getting updates, the money is better spent elsewhere.

## What changes the repair price

The part, not the labour. A screen with an OLED panel costs several times a screen with an LCD. A phone with a curved screen costs more than a flat one. Ask for the price of the part before agreeing.

## Aftermarket screens

Cheaper, and the difference shows: worse brightness in sunlight, worse touch response, and sometimes no fingerprint reader. For a phone you will keep a year, it is a fair trade. For one you will keep three, it is not.

## When to replace instead

A cracked screen on a phone with a worn battery and no more updates is throwing money at a device that is finished. A cracked screen on a two-year-old phone that still gets updates is a repair every time.""",
 sections=["gadgets", "howto"]),
]

path = "/workspace/tech/data/posts.json"
posts = json.load(open(path, encoding="utf-8"))
have = {p["slug"] for p in posts}
added = [p for p in NEW if p["slug"] not in have]
posts.extend(added)
json.dump(posts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total", len(posts))
