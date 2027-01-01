import json, os

NEW = [
dict(slug="phone-speaker-not-working", category="Phones", query="phone speaker not working",
 title="Phone Speaker Not Working: What to Check Before You Pay for a Repair",
 excerpt="A quiet or dead phone speaker is often lint, a stuck audio route or a setting. These checks tell you which one before a repair shop does.",
 body="""A phone whose speaker has gone quiet, crackly or silent is usually blocked by something physical, or it is sending sound somewhere else. Work through the checks below before you accept a repair quote: several of them cost nothing.

## Check where the sound is going

Play a video and watch the volume slider. If the phone thinks headphones are plugged in, the speaker stays silent. This happens with lint in the jack, with a broken headphone port, or with a Bluetooth device still connected in another room. Turn Bluetooth off completely, unplug anything in the port, and try again.

On iPhone, look at Control Centre: the audio output button tells you where sound is being routed. On Android, the media output picker does the same.

## Look at the speaker grille

The earpiece slot at the top of the phone and the speaker holes at the bottom collect pocket lint and dust. A soft toothbrush, dry, brushed gently across the grille with the phone off, clears a surprising number of "dead speaker" cases. Do not push a pin into the holes: you can puncture the mesh and make it worse.

If the phone has been near water, the speaker can sound muffled for a day while moisture dries. Leave it in a dry, warm room, not in rice, and do not charge it while it is wet.

## Separate calls from media

Two different speakers do two different jobs: the earpiece plays call audio, the bottom speaker plays music and video. Test both.

- If calls are quiet but video is fine, the earpiece is the problem.
- If video is quiet but calls are fine, the bottom speaker is the problem.
- If both are quiet, the fault is more likely software or the audio chip.

On a call, press the speakerphone button. If the other person becomes loud, the earpiece is blocked or failing, and the phone's main speaker is fine.

## Software checks worth two minutes

Restart the phone. Then check for a system update: audio routing bugs do get fixed. On Android, booting into safe mode rules out an app that grabbed the audio session; if the speaker works in safe mode, an installed app is the cause. On iPhone, check Settings, Sounds and Haptics, and make sure the ringer and alert slider is not at zero. Also turn off any "reduce loud sounds" or hearing-safety limiter, which caps volume.

## When it is a hardware fault

If the speaker is silent at full volume after a restart, with no headphones and no Bluetooth, and the grille is clean, the speaker module or its contacts are the likely fault. On most phones the bottom speaker is a small part that a shop can replace in under an hour, and the part is cheap. Ask for the price of the part and the labour separately, and ask whether the repair keeps the phone water resistant. After a speaker replacement, most phones lose their factory water seal, so treat the phone as splash resistant at best.""",
 sections=["phones", "howto"]),

dict(slug="printer-offline-windows-11", category="How-to", query="printer offline problem how to fix windows 11",
 title="Printer Offline in Windows 11: How to Get It Back Online",
 excerpt="An offline printer is usually a Windows setting, a sleeping printer or a stale queue, not a broken machine. Here is the order that fixes it.",
 body="""Windows says the printer is offline while the printer itself is powered on and connected. In most cases the printer is fine and Windows is holding an old state. The checks below go from the fastest to the most thorough.

## Clear the queue first

Open Settings, Bluetooth and devices, Printers and scanners, click the printer, then Open print queue. If a job sits there with an error, cancel every job. A single stuck job keeps the whole printer marked offline, and Windows will not retry until the queue is empty.

If the queue refuses to clear, stop the Print Spooler service: press Windows key, type services, open Services, find Print Spooler, right click and Restart. Then clear the queue again.

## Turn off "use printer offline"

In the same print queue window, open the Printer menu. If "Use Printer Offline" has a tick next to it, click it to clear. This single toggle accounts for a large share of offline reports, because Windows switches it on automatically when a job fails.

## Wake the printer and check the connection

Most home printers go to sleep and do not answer for a few seconds. Press a button on the printer to wake it, then print a test page from the printer's own menu. If the printer can print its own test page, the hardware is fine and the problem is between the printer and the PC.

- **USB:** try another port, and skip any hub.
- **Wi-Fi:** confirm the printer is on the same network as the PC. A printer on the guest network, or on a 5 GHz band the printer does not support, will look offline.
- **Fixed IP:** if the printer's address changed after a router reboot, Windows keeps looking at the old one. Give the printer a fixed address in the router, then re-add it in Windows.

## Reinstall the printer the clean way

If it is still offline, remove the printer in Settings, then add it again with Add device. For a network printer, choose "Add manually" and enter the printer's IP address rather than relying on discovery.

Download the driver from the printer maker's site rather than letting Windows pick a generic one. Generic drivers print, but they often lose status reporting, and a printer that cannot report status gets marked offline when a job is slow.

## The router is sometimes the culprit

Wireless printers that drop offline every few days are usually losing their DHCP lease or their Wi-Fi association. A fixed IP plus a 2.4 GHz connection, with band steering off for that device, fixes most repeat offenders. If the printer only disappears after the router restarts, that is the tell.""",
 sections=["computers", "howto"]),

dict(slug="phone-touch-not-working", category="Phones", query="phone touch not working",
 title="Phone Touch Not Working: What You Can Try, and When It Is the Screen",
 excerpt="A touchscreen that ignores you can be a dirty screen, a case, a software hang or a failing digitizer. These checks sort one from the other.",
 body="""A phone whose touch stops responding is hard to diagnose because you cannot use the screen to fix it. Start with the checks that need no touch at all, then work towards the ones that do.

## Rule out the obvious in one minute

Take the case and screen protector off. A protector with a bubble, or a case that presses on the edge of the glass, causes dead zones and ghost touches, especially on curved screens. Clean the screen with a dry microfibre cloth: grease and water drops confuse a capacitive panel.

Then try the phone with dry hands. A wet or gloved finger will not register, and a cracked screen with moisture in the crack behaves the same way.

## Force a restart without the touchscreen

- **iPhone:** press volume up, then volume down, then hold the side button until the Apple logo appears.
- **Android:** hold power for 15 to 20 seconds. On phones with a non-removable battery this forces a reboot.

If the touch works after the restart, the panel is fine and something in software had hung. Watch for it happening again after a specific app or after charging.

## Check whether part of the screen is dead

If you can get into the phone, open a drawing app or a notes app and drag a finger slowly across the whole screen in rows. A band where the line breaks is a hardware fault in the digitizer. A screen that works everywhere except one corner is usually pressure from the case.

## Safe mode and updates

On Android, booting into safe mode tells you whether an app is interfering. If touch works in safe mode, uninstall the last apps you added. Also check for a system update: touch and digitiser fixes ship in point updates more often than people expect.

## When the digitizer is failing

Signs that it is hardware and not software:

- The touch fails only in one area, in the same place each time.
- The phone registers touches you did not make, or opens apps by itself.
- The screen flickers or shows lines at the same time.
- It started after a drop, a bend in a pocket, or a repair.

A screen replacement fixes it, and on most phones the glass and digitizer come as one unit. Ask for the price of the part and the labour separately, and ask whether the repair keeps the phone's water resistance, because most screen swaps lose it.

## Getting your data out first

If the screen is dead and you need the phone's contents, connect it to a computer and back it up before the repair. On Android, a USB mouse through an OTG adapter lets you control the phone with a cursor, which is enough to unlock it and start a backup. On iPhone, a Lightning or USB-C to USB adapter does the same with a wired mouse.""",
 sections=["phones", "howto"]),

dict(slug="cast-phone-to-tv", category="How-to", query="cast phone to tv without wifi",
 title="How to Cast Your Phone to a TV, With or Without Wi-Fi",
 excerpt="Casting works over your home network, over a direct link, or over a cable. Pick the route that matches what you have and what you are watching.",
 body="""Casting a phone to a television sounds like one feature but it is three different things: mirroring the screen, sending a video link to the TV's own app, and plugging in a cable. Which one you need depends on whether the TV is smart, whether you have Wi-Fi, and whether the app allows it.

## The easy case: a smart TV on the same Wi-Fi

Both devices on the same network is the setup that works best.

- **iPhone:** open Control Centre, tap Screen Mirroring, choose the TV. The TV must support AirPlay. Most recent Samsung, LG, Sony and Hisense sets do.
- **Android:** open the quick settings panel and tap Cast or Smart View. Pick the TV. This uses Google Cast or Miracast depending on the phone.

If the TV does not appear, check that both are on the same network and not one on 5 GHz and the other on a guest network. Guest networks block device discovery by design, and that is the most common reason a TV never shows up.

## Without Wi-Fi

No network does not mean no casting.

- **Direct Wi-Fi:** many TVs run their own access point for mirroring. Turn the TV's mirroring mode on and connect the phone to the TV's network name. You lose internet on the phone while connected.
- **Mobile hotspot:** turn on the phone's hotspot and connect the TV to it. Casting then works as if you were on a normal network, and the video streams over mobile data. Watch your data allowance.
- **Cable:** a USB-C to HDMI adapter, or a Lightning Digital AV adapter on older iPhones, mirrors the screen with no network at all. This is the most reliable route in a hotel room. The adapter must support video out; cheap charge-only adapters do not.

## Sending video instead of mirroring

For YouTube, Netflix and most streaming apps, use the cast icon inside the app rather than screen mirroring. The TV fetches the video itself, so the phone can lock or leave the room and playback continues. Mirroring drains the battery and drops frames by comparison.

Some apps block casting for rights reasons. If the cast icon is missing in an app that usually has one, that is the app's decision, not a fault in your phone.

## When the TV is not smart

A streaming stick plugged into HDMI adds AirPlay and Google Cast to any TV with a free port. That is cheaper than replacing the set, and it solves the discovery problems that older smart TVs have.

## What usually goes wrong

- **Video plays but no sound:** the phone is still sending audio to a Bluetooth speaker. Disconnect it.
- **Mirroring is laggy:** normal for games, fine for slideshows. Use the in-app cast button for video.
- **The TV drops the connection every few minutes:** weak Wi-Fi at the TV. Move the router or use a cable.""",
 sections=["gadgets", "howto"]),

dict(slug="whatsapp-not-sending-messages", category="Apps", query="whatsapp not sending messages",
 title="WhatsApp Not Sending Messages? The Fixes That Work, in Order",
 excerpt="One contact, one group or everyone: the pattern tells you whether the problem is your connection, your storage or the app itself.",
 body="""WhatsApp that will not send is either offline, out of storage, out of date, or blocked from the network it needs. The symptom pattern narrows it down faster than trying fixes at random.

## Read the pattern first

- **One chat only:** the other person may have blocked you, deleted the chat, or changed their number. Try a voice call to that contact.
- **Groups only:** you may have been removed, or the group is restricted. Ask another member.
- **Everything:** your connection, your storage, or the app.
- **Only on mobile data:** your carrier or your data settings.
- **Only on Wi-Fi:** the network blocks WhatsApp, common on hotel and office Wi-Fi.

## Check the connection properly

Open a web page in the browser. WhatsApp can show "connecting" for minutes after the rest of the phone is online, because it holds a stale socket. Toggling airplane mode for ten seconds forces it to reconnect.

If you are on mobile data, check that WhatsApp is allowed to use it. On Android: Settings, Apps, WhatsApp, Mobile data and Wi-Fi, and make sure background data is on. On iPhone: Settings, Mobile Data, and the WhatsApp switch.

## Storage and date

A phone with no free space cannot write the message to its database, and WhatsApp fails quietly. Keep at least a gigabyte free.

A wrong date also stops sending, and this one is easy to miss: WhatsApp refuses messages when the phone's clock is far from the server's. Set the date and time to automatic.

## Update, then restart

Update WhatsApp from the store. Then force close it and reopen. On Android you can also clear the app cache, which is safe: Settings, Apps, WhatsApp, Storage, Clear cache. Do not clear data, which deletes your chats.

## When it is the network

Some office, school and hotel networks block WhatsApp's servers. Test on mobile data. If it works there, the network is the cause and a VPN would fix it, though many people prefer to wait until they are on another network.

## Reinstalling without losing chats

Before you reinstall, back up: Settings, Chats, Chat backup, Back up now. The backup goes to Google Drive or iCloud. Reinstall, verify with your number, and restore.

If messages to one person still fail after all of this, ask them to send you a message first. A chat that only fails in one direction is usually an issue on their side, not yours.""",
 sections=["apps", "howto"]),

dict(slug="sd-card-corrupted", category="How-to", query="sd card corrupted fix without format",
 title="SD Card Corrupted: How to Fix It Without Formatting First",
 excerpt="Formatting erases what you are trying to save. These steps read the card, repair the file system, and only then talk about formatting.",
 body="""A corrupted SD card usually means the file system, not the memory chips. The card can be unreadable in a phone or camera and still hold every photo. The order below protects the data first.

## Stop writing to the card

Every write risks overwriting what you want back. Take the card out of the camera or phone and use a card reader on a computer from here on.

## Copy what you can read

Plug the reader in and open the card. If files appear, copy them off now, in small batches, and skip anything that hangs. If the card does not appear at all, move to the next step.

On Windows, a card that shows as RAW, or that Windows offers to format, has a damaged file system. Do not accept the format prompt.

## Repair the file system

- **Windows:** open Command Prompt as administrator and run chkdsk X: /f where X is the card's letter. This repairs the file table without erasing files.
- **Mac:** open Disk Utility, select the card, and run First Aid. Use Repair Disk, not Erase.

Both tools fix a damaged directory often enough to make the card readable again. If the repair completes and the files appear, copy everything off immediately, then replace the card.

## Recovery software, before formatting

If the card is still unreadable, recovery software can read past a broken file system. Free options exist for photos and small files, and paid ones recover more per run. The rules are the same for all of them: recover to a different drive, never to the card itself, and stop at the first run that returns your files.

## When formatting is the right answer

Format only when the data is already copied or not needed. Use the camera or the phone to format the card rather than the computer, because a camera expects its own layout. On a computer, choose exFAT for cards over 32 GB used across devices, FAT32 for smaller ones and older cameras.

A full format, not a quick one, marks bad blocks and gives you an honest picture of the card's health.

## Why cards corrupt

The common causes are removal without ejecting, a failing card, a cheap card that lies about its capacity, and power loss during a write. Cards do wear out: they have a limited number of writes and no moving parts to warn you. If a card corrupts twice, replace it. The price of a card is lower than the price of the photos on it.""",
 sections=["computers", "howto"]),

dict(slug="mouse-not-working-laptop", category="Computers", query="mouse not working windows 11",
 title="Mouse Not Working on a Laptop: Fixes for Windows 11 and Mac",
 excerpt="A dead mouse is the port, the battery, the driver or the surface. These checks find which in a few minutes, with the keyboard only.",
 body="""A mouse that stops working leaves you driving with the keyboard, so the fixes below assume you may not have a pointer. Every Windows step can be done from the keyboard.

## Start with the physical checks

- **Wired:** try another USB port, and skip any hub or dock. A port that charges a phone can still fail to carry data.
- **Wireless with a dongle:** check the battery first, then re-seat the dongle in a port on the machine itself.
- **Bluetooth:** check the battery, then turn the mouse off and on, and reconnect it from Settings, Bluetooth and devices.

A mouse that lights up but does not move the pointer has power but no data. That points at the receiver or the pairing, not the battery.

## Check the surface

Optical mice fail on glass, on glossy black desks and on some mousepads with a printed pattern. Put a sheet of paper under the mouse. If the pointer moves, the surface was the problem. This is the cheapest test and it catches a real number of cases.

## Windows 11 with the keyboard only

Press the Windows key, type device manager, press Enter. Arrow down to Mice and other pointing devices, expand it with the right arrow, and look for a warning icon.

- If the mouse is listed with an error, press Enter on it and choose Update driver, then Search automatically.
- If it is not listed at all, the port or the cable is dead. Unplug and replug, then press Action, Scan for hardware changes.

Then check Settings, Bluetooth and devices, Mouse, and confirm the mouse is not disabled. Windows also has a toggle that hides the pointer while typing, which can look like a dead mouse.

## The touchpad as a control

If the touchpad works, use it to reinstall the mouse driver: Device Manager, right click the mouse, Uninstall device, then restart. Windows reinstalls it on boot.

If the touchpad is also dead, the laptop may have disabled both through a function key. Look for a key with a touchpad icon, usually F6 to F9, and press it with Fn.

## When it is the machine

A mouse that works on another computer and fails on yours points at the laptop's USB controller or its drivers. A mouse that fails on every computer is the mouse. Test before buying: one minute with another machine settles it.""",
 sections=["computers", "howto"]),

dict(slug="iphone-update-failed", category="Phones", query="iphone update failed",
 title="iPhone Update Failed: What to Do, and What the Error Numbers Mean",
 excerpt="Most failed iOS updates are storage, network or a stuck download, not a broken phone. Here is the order that recovers it without losing data.",
 body="""An iPhone that will not finish an update is usually short of space or holding a half-downloaded file. The phone is rarely the problem, and the update can almost always be completed without erasing anything.

## Free up space first

iOS needs several gigabytes free to unpack an update. Settings, General, iPhone Storage shows what is using space. Offload large apps you rarely open, and clear the biggest photo and video caches. If the update has already downloaded and failed, delete it: Settings, General, iPhone Storage, find the update, delete it, then download again. A corrupt download is the single most common cause.

## Use Wi-Fi and a charger

Updates over mobile data fail more often, and the phone will not install below a set battery level. Plug in, join a stable Wi-Fi network, and keep the screen on until the download finishes.

## Try the cable route

If the over-the-air update keeps failing, update through a computer. On a Mac with macOS Catalina or later, open Finder and select the phone. On Windows or an older Mac, use the Apple Devices app or iTunes. Choose Check for Update, not Restore. Update keeps your data; Restore erases the phone.

## What the error numbers mean

- **Error 4013, 4014, 9:** the phone and computer lost contact, or the cable or port is faulty. Try another cable, another USB port and another computer before assuming hardware.
- **Error 4000, 4005, 4014:** usually a network problem during the firmware download. Retry on a different connection.
- **Error 100, 101, 3004:** the download or the connection dropped. Delete the update file and start again.
- **Error 3194:** the phone cannot reach Apple's signing server. Check your hosts file and any VPN or DNS filter, then retry.

Error numbers are a starting point, not a diagnosis. The same number appears for a cable fault and for a server hiccup.

## If the phone is stuck on the Apple logo

Force a restart: volume up, volume down, then hold the side button. If it comes back, the update finished or rolled back and you can retry.

If it stays stuck, put the phone into recovery mode and use Update, not Restore, from the computer. Update reinstalls iOS and keeps your data. Only restore from a backup if update fails twice, because restore is the step that costs you the last backup gap.

## Before the next attempt

Take a backup. An iCloud backup or a computer backup turns a failed update from a disaster into an inconvenience, and it takes one tap in Settings, your name, iCloud, iCloud Backup.""",
 sections=["phones", "howto"]),

dict(slug="stop-spam-emails", category="Security", query="spam emails how to stop",
 title="Spam Emails: How to Stop Them in Gmail, Outlook and on iPhone",
 excerpt="Spam gets through when filters have nothing to learn from. Reporting, unsubscribing and blocking work differently, and mixing them up makes it worse.",
 body="""Spam is not one problem. There is bulk marketing you once signed up for, outright fraud, and phishing that imitates a service you use. Each needs a different response, and the wrong one increases the volume.

## Report, do not just delete

In Gmail, use Report spam. In Outlook, use Junk. Deleting leaves the filter with no signal; reporting teaches it. Two weeks of consistent reporting changes what reaches the inbox more than any setting.

Never click unsubscribe on mail you did not sign up for. A reply confirms your address is live and read, and the volume goes up. Unsubscribe only from senders you recognise, and use the link only when the message comes from a brand you actually dealt with.

## Turn on the filters you already have

- **Gmail:** Settings, Filters and Blocked Addresses, Create a filter. Match on the sender domain, the subject pattern or a phrase, then choose Delete it or Skip the inbox.
- **Outlook:** Settings, Mail, Junk email, Blocked senders and domains.
- **iPhone Mail:** the built-in filter moves unknown senders to a separate list, which stops them from interrupting you even when they arrive.

Filters that match on a pattern catch the whole campaign, not one message.

## Protect the address itself

Most spam lists are built from addresses published online. Use a separate address for shops, forums and downloads, and keep your main address for people and accounts that matter. If your address appears in a data breach, expect a wave of mail aimed at you specifically, written with details from that breach.

## The signs of a phishing message

- It asks you to log in through a link.
- The sender address is close to a real one but not exact.
- It creates urgency about a payment, a delivery or an account closure.
- The greeting is generic, or uses your email prefix instead of your name.

Open the service directly from its app or by typing the address, never from the link.

## When spam arrives in bulk

If the volume jumps suddenly, check whether your address is being spoofed: you may get bounce messages for mail you never sent. That is annoying but does not mean your account is compromised. Change the password and turn on two-factor authentication anyway, and check sent mail for anything you did not send.""",
 sections=["security", "howto"]),

dict(slug="antivirus-for-android", category="Security", query="best antivirus for android",
 title="Do You Need Antivirus for Android? What It Stops and What It Does Not",
 excerpt="Android malware is real, but most of it arrives through sideloaded apps and permission grants. An antivirus app helps with less than people expect.",
 body="""Android has a malware problem, and an antivirus app is not the fix most people think it is. Knowing what actually protects a phone saves money and stops you trusting a green tick that means little.

## What Google already does

Play Protect scans apps when you install them and periodically afterwards. It is on by default and it blocks known malicious apps from the Play Store. Most Android phones also sandbox every app, so one app cannot read another's data without permission.

That covers the common case: an app from the Play Store that turned out to be bad.

## Where the real risk is

- **Sideloaded apps.** APK files from websites, Telegram groups and "free premium" downloads are the main route for Android malware. Play Protect warns, but people tap through.
- **Accessibility permissions.** A malicious app granted accessibility control can read the screen and tap for you. This is how banking trojans work on Android.
- **SMS and notification access.** Apps that read notifications can capture one-time codes.
- **Fake update and cleaning apps.** These often are the malware.

None of these are stopped by scanning files. They are stopped by not installing them, and by reviewing permissions.

## What an antivirus app adds

A reputable security app can scan sideloaded files, warn about phishing links, and flag apps that request dangerous combinations of permissions. That is worth something if you install apps from outside the store.

It cannot fix a phone that already gave a bad app accessibility access, and it cannot stop you from approving a payment to a fraudster. Several paid antivirus apps for Android are mostly a VPN and a cleaner with a scanner attached.

## The checks that actually protect you

- Install from the Play Store only. If you must sideload, scan the file and read the permissions first.
- Review accessibility and notification access monthly: Settings, Accessibility, and Settings, Notifications, Device and app notifications.
- Turn on two-factor authentication for your Google account with an app or a passkey, not SMS.
- Keep the phone updated. Most exploited Android flaws are patched in monthly updates, and an unpatched phone is the real risk.
- Ignore calls and messages that ask you to install a "support" app.

## If you want an app anyway

Use one from a company that publishes security research, keep it to a single app, and do not pay for a version that only adds a cleaner. Then spend the rest of the effort on the permission checks above, which stop more attacks than any scanner.""",
 sections=["security", "apps"]),
]

path = os.environ.get("POSTS_PATH", "data/posts.json")
posts = json.load(open(path, encoding="utf-8"))
have = {p["slug"] for p in posts}
added = [p for p in NEW if p["slug"] not in have]
posts.extend(added)
json.dump(posts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total", len(posts))
