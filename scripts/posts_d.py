POSTS = [
dict(slug="ssd-specs", category="Hardware", image="img-ssd",
 title="SSD Shopping: What the Numbers on the Box Mean",
 excerpt="Sequential speed is the number printed largest and the one that matters least. Here is what to compare instead.",
 body="""Every solid-state drive box shouts a sequential read speed, usually in the thousands of megabytes per second. That number is real, and it is the least useful figure for everyday use, because everyday use is not sequential.

## What sequential speed measures

Sequential throughput is what you get copying one enormous file. It is the best case, and it is easy to market. Loading an application, opening a document or booting a system is a different pattern: many small reads scattered across the drive.

## The figures that describe real use

- Random read and write at small block sizes, usually quoted in IOPS. This is what makes a system feel responsive.
- Sustained write speed after the cache empties. Many cheap drives write fast for a few gigabytes, then fall to a fraction of the advertised speed. Reviews that test a long copy reveal this; the box never does.
- Endurance, quoted as total bytes written. A drive rated for a small number of writes will wear out sooner under heavy use.
- Latency under load, which is where cheap controllers fall apart.

## The interface matters as much as the drive

A very fast drive on an older connection runs at the connection's speed. Check what your machine supports before buying. On desktops, the slot type and the number of lanes decide the ceiling; on laptops, whether the drive is replaceable at all decides whether this purchase is possible.

## Heat and throttling

Fast drives generate heat and slow themselves down when hot. In a thin laptop without a heatsink, a premium drive can perform below a cheaper, cooler one in sustained work. For a desktop, a small heatsink is worth having.

## What to buy for each job

- Everyday laptop or desktop: a mainstream drive from a brand that publishes endurance figures, at the capacity you actually need. The fastest model is not the point.
- Video editing or large datasets: capacity and sustained write speed, plus cooling.
- Old machine being revived: any reputable solid-state drive is a huge improvement over a mechanical disk, and the cheapest reputable one will do.

## Two things people get wrong

Buying too small to save a little money, then living at 95 percent full, which slows writes and shortens life. And buying on the strength of a single headline number instead of a review that tests sustained performance and thermals.

## The short version

Ignore the biggest number on the box. Look for random performance, sustained write speed, endurance, and whether the drive fits and stays cool in your machine. That is the whole decision."""),

dict(slug="backup-windows-pc", category="How-to", image="img-pc-backup",
 title="How to Back Up a Windows PC So a Crash Costs You an Afternoon",
 excerpt="Most people back up their documents and lose their settings, their photos and their time. This is the version that restores quickly.",
 body="""A backup is only as good as the day you restore it. The goal is not a copy of every file; it is being able to get back to work within an afternoon, on the same machine or a different one.

## Decide what you are protecting against

- A drive that fails. You need the data somewhere else.
- Ransomware or a bad update. You need a copy that the malware cannot reach, and a way to boot the machine.
- Theft or loss. You need an off-site copy.
- A mistake: a file deleted or overwritten. You need version history, not just a mirror.

## The practical setup

1. OneDrive, Google Drive or similar for documents you are actively working on. It gives version history and off-site copies without thinking about it. Check that the folders you care about are actually syncing, since desktop and documents are not always included by default.
2. A full image backup, monthly, to an external drive. Windows has a built-in system image tool, and third-party tools add scheduling and verification. This is the copy that restores the whole machine, settings included.
3. A second copy of the important folders on a drive you keep somewhere else, or a second cloud account. This is the copy that survives ransomware, because it is not mounted when the malware runs.
4. A note of your software and licence keys, kept somewhere that is not the machine being backed up.

## Verify, or it is not a backup

Plug the external drive in and open a file from it. Then do a test restore of one folder to a different location. Once a year, boot from the recovery media you made, or at least confirm it exists. A backup you have never restored is a hope.

## What people forget

- Browser profiles and password manager exports. Without them, a restore means logging into everything again, one code at a time.
- Photos on the phone, which may not be in the PC backup at all.
- Mail stored locally in a desktop client.
- Project files with dependencies: a document that references images, fonts or data files is useless alone.

## The ransomware rule

If your only backup is a drive permanently plugged into the computer, ransomware will encrypt it too. Keep one copy disconnected or offline, and connect it only to update.

## How long it should take to restore

Aim for a day. If your plan involves reinstalling an operating system, finding drivers for an old laptop and remembering which applications you used, it will take a week. The image backup exists to make it a day."""),

dict(slug="phone-updates-matter", category="Security", image="img-updates",
 title="Why Phone Updates Matter More Than New Features",
 excerpt="The update you keep postponing is mostly security fixes. What actually happens when you skip them.",
 body="""Phone update prompts are easy to dismiss. They arrive at the wrong moment, they promise features nobody asked for, and they take twenty minutes. Underneath the feature list, though, most of an update is security work, and the delay is where the risk lives.

## What is inside a typical update

- Fixes for vulnerabilities that are already known publicly. Once a flaw is patched and documented, the details become a map for anyone who wants to exploit it on devices that have not updated.
- Fixes for flaws that are being exploited in the wild, which is why some updates are pushed urgently.
- Changes to how the system isolates applications from each other and from your data.
- Occasionally, a new feature.

## Why the timing matters

The gap between a fix being published and a device being updated is the dangerous window. Attackers know which devices are behind, because the operating system version is often visible to the sites and services the device talks to.

## The exception people forget: apps

System updates are only half of it. Apps get updated separately and carry their own fixes. Setting apps to update automatically, and keeping the browser current, closes a large share of the exposure. A current system with a year-old browser is not protected.

## What to do if your phone is out of support

Manufacturers stop shipping updates after a few years. When that happens, the device keeps working and stops being safe for banking, email and anything with money in it. Options are to use it for offline tasks, or to replace it. There is no third-party fix that restores vendor security updates.

## Practical settings

- Turn on automatic updates for the system and for apps.
- Update before travel and before any period where you will rely on the phone for payments.
- Restart after a system update: many fixes only apply fully after a reboot.
- Check the security patch level in the settings; if it is more than a few months old, the device is not being updated.

## The trade people resent

Updates sometimes slow an older phone or change a feature people liked. That is a real cost. The reasonable approach is to update promptly for security and to delay a major version upgrade by a week or two if you depend on the device, not to skip security patches for months.

## The short version

Treat the update prompt as maintenance, not as a sales pitch. Fifteen minutes now is cheaper than a compromised account later."""),

dict(slug="fake-password-reset", category="Security", image="img-reset-scam",
 title="When a Password Reset Email Is an Attack",
 excerpt="A reset email you did not ask for is either a mistake or a probe. The difference is what you do next.",
 body="""An email saying your password was reset, or a code you did not request, is unsettling. The instinct is to click the link and check. That instinct is exactly what the attacker is counting on.

## The two possibilities

Either someone typed your address into a reset form by mistake, or someone has your address and is probing: they want to know whether the account exists, whether you will click, and whether the second factor is weak. Sometimes the email is entirely fake and the link goes to a copy of the login page.

## The rule that resolves both

Never use the link in the email. Open the service by typing its address yourself, or through an app you already have. If a reset really happened, the service will show it, and you can act from inside the real site. If nothing happened, you have lost nothing but a minute.

## What to do when the code arrives unrequested

A verification code with no sign-in attempt means someone has your password and is at the second step. Do not enter the code anywhere, do not share it, and change that password now from a device you trust. Then check the account's active sessions and sign out everything you do not recognise.

## Reading the email properly

If you want to inspect it, look at the sender address rather than the display name, and at where the links point. A reset email from a real service usually does not ask you to confirm anything beyond opening the link, and it never asks for your password, a card number or a code by reply.

## What attackers get from the reply

Some of these emails are not after a click at all. They are after a conversation: "confirm your identity by replying with your date of birth", or "our team will call you, please confirm the code we send". Any reply confirms the address is live and read by a person.

## Protecting the account before this happens

- Two-factor authentication with an app or a security key, so a stolen password is not enough.
- A unique password for the email account itself, since it is the reset route for everything else.
- Recovery options reviewed once a year, with old phone numbers removed.
- Alerts on for new sign-ins where the service offers them.

## The habit

Treat any unexpected security email as a signal to open the service directly, never through the message. That one habit defeats most of these attacks, including the well-made ones."""),

dict(slug="streaming-costs", category="Buying", image="img-streaming",
 title="Cutting Streaming Costs Without Losing What You Watch",
 excerpt="The average household now pays for several services and watches two. A few honest questions fix that.",
 body="""Streaming crept up on everyone: one service became four, each raised its price, and the total is now a monthly bill people avoid looking at. The fix is not cancelling everything; it is paying for what you actually watch.

## Start with the truth, not the intention

List every subscription and the amount. Then, for two weeks, note what you actually watch and on which service. The gap between the list and the notes is where the money is.

## The four moves that work

- Rotate instead of stacking. Most services have a month of good shows and then nothing you want. Subscribe for a month, watch what you came for, cancel, move on. Nothing is lost: the catalogue stays there.
- Cancel the ones kept "for the kids" or "in case". If nobody opened it in a month, it is a donation.
- Check what your other subscriptions already include. A phone contract, a delivery membership or a bank package sometimes includes a streaming tier nobody activated.
- Downgrade the tier before cancelling. The cheaper tier with ads is often fine, and the top tier with extra screens matters only if several people watch at once.

## Beware the annual trap

Annual plans are cheaper per month and worse if you would have cancelled after two months. Pay annually only for the service you watch every week.

## The shared-account question

Household sharing is allowed by most services within one home; sharing outside it usually breaks the terms and increasingly gets detected. Do not build a plan on it.

## What not to do

Do not use pirated services or "lifetime" accounts sold cheaply. They disappear, they carry malware risk, and they put payment details in the hands of strangers.

## A realistic monthly target

Most households can cut their streaming spend by half without losing anything they watch, simply by keeping one primary service and rotating a second. Set a calendar reminder for the end of the month to decide whether the current one earned another month.

## The bigger point

The point is not frugality for its own sake. It is that a subscription you do not use is a small, permanent leak, and a handful of them is a bill you could have spent on something you actually want."""),

dict(slug="mechanical-keyboards", category="Hardware", image="img-keyboard",
 title="Mechanical Keyboards: What Actually Matters",
 excerpt="Switch type is the marketing, not the experience. These are the parts that decide whether you like typing on it.",
 body="""Mechanical keyboards are sold on switch colour and sound. Those matter less than people expect. What decides whether a keyboard feels good in daily use is the layout, the case, the keycaps and the stabilisers.

## Layout before anything

- Full size with a number pad, tenkeyless without one, or a compact layout that removes keys and moves others. If you use a number pad, losing it is a daily annoyance. If you do not, the desk space is a real gain.
- Check where the arrow keys and function keys ended up on compact boards. Some layouts require holding a key for basic functions, which is fine for some people and unbearable for others.
- Look at the physical width and the key spacing. A cramped keyboard causes more typos than a bad switch ever will.

## Switches, briefly

Linear switches are smooth, tactile switches have a bump, clicky switches make noise. Noise is the deciding factor in an office or a shared room: clicky switches are a genuine social problem. Beyond that, most people adapt to any switch within a week, which is why switch choice is the least important decision.

## The parts that separate good from cheap

- Stabilisers under the long keys. Cheap ones rattle and feel loose; good ones feel solid. This is the single biggest difference between a budget board and a good one.
- Keycaps. Material and thickness affect sound and feel, and legends that wear off in a year are a sign of a cheap set.
- Case rigidity. A plastic case that flexes sounds hollow and feels worse than a solid one.
- Connectivity. Wired is simplest and always works. Wireless adds convenience and one more thing to charge; check whether it can be used wired while charging.

## Do not buy on sound alone

Videos of typing sounds are recorded, compressed and played through your speakers. A keyboard that sounds lovely online may feel wrong under your fingers, and the sound changes the moment it sits on a different desk.

## What to do with a keyboard you already own

Clean it: dust and crumbs under the keys cause most of the "sticky key" complaints. If a key feels wrong, check whether the keycap is seated properly before assuming the switch has failed.

## The honest recommendation

Pick a layout that matches how you type, prioritise good stabilisers and a rigid case, choose a quiet switch if anyone else shares the room, and spend the rest on a keyboard you can repair. Everything else is preference dressed up as specification."""),

dict(slug="public-wifi-risky", category="Security", image="img-public-wifi",
 title="Public Wi-Fi: What Is Actually Risky",
 excerpt="The old advice is out of date in some places and still right in others. What to worry about and what to ignore.",
 body="""The warnings about public Wi-Fi have been repeated so often that they have become noise. Some of the original risks are largely gone, because almost everything is encrypted now. Others remain, and they are not the ones people worry about.

## What is largely fixed

Traffic on most sites and apps is encrypted with HTTPS. Someone on the same network can no longer read your passwords or the pages you visit in plain text, which was the classic café Wi-Fi attack. Certificate warnings exist precisely to catch interception attempts, which is why you should never click past one.

## What is still a real risk

- Fake networks. A network named after the café, run by someone in the room, captures everything that is not encrypted and serves you fake login pages. Confirm the network name with staff rather than picking the strongest signal.
- Captive portals that ask for too much. A hotel Wi-Fi asking for a card number, a social login and your date of birth before you can read a page is collecting data, not authenticating you.
- Device exposure. On a network where devices can see each other, an unpatched laptop with file sharing on is reachable. Set public networks to "public" in the system settings so sharing is off.
- Malware downloads. The network is not the threat; the thing you were persuaded to download is.

## What to actually do

- Turn on the system's firewall profile for public networks, which is the default on most systems if you answer the prompt honestly.
- Keep the browser and operating system updated, since encryption protects against interception, not against a compromised browser.
- Use the service's app where one exists, rather than a browser login on a shared network.
- Avoid doing your banking on a network you do not trust, not because the traffic is readable, but because a fake network can serve you a convincing fake page.
- A VPN is genuinely useful here: it removes the local network from the picture. It does not make you anonymous, and it is not required for ordinary browsing.

## The thing people miss

The riskiest moment on public Wi-Fi is not the browsing. It is leaving the laptop unlocked while you get a coffee, and joining a network called "Free Airport WiFi" that someone set up to be helpful.

## The short version

Do not click past certificate warnings, do not type card details into a captive portal, set the network as public, and keep the machine updated. That covers nearly all of it."""),

dict(slug="laptop-battery-longevity", category="How-to", image="img-laptop-battery",
 title="How to Make a Laptop Battery Last Longer",
 excerpt="Charge limits, heat and a handful of settings decide whether a laptop battery lasts two years or five.",
 body="""Laptop batteries are consumable parts, but how long they last is mostly a matter of heat and charging habits. A few changes add years.

## Charge limits are the biggest lever

Lithium cells age fastest when held at full charge, especially while warm. Many laptops now offer a charge limit in the manufacturer's power software: often 80 percent, sometimes a custom threshold. If you use the laptop plugged in most of the day, set the limit and accept a little less runtime when you unplug. This single setting does more than everything else combined.

## Heat, again

- Do not use the laptop on a duvet, a cushion or a lap that blocks the vents. The battery sits next to the heat source.
- Do not leave it in a hot car or in direct sun. Heat damage is cumulative and permanent.
- Keep the fan and vents clean. A laptop that runs hot all day cooks its own battery.

## Settings worth changing

- Reduce screen brightness, which is the largest single draw.
- Set the screen to sleep quickly when idle, and the machine to sleep rather than stay awake.
- Turn off background sync for things you do not need when on battery.
- On a machine with a dedicated graphics chip, set it to use integrated graphics on battery for everyday work.

## Habits that help

- Charge to about 80 percent for daily use if the machine allows it, and charge fully only before a long day away.
- Avoid running to zero regularly; deep discharges stress the cells.
- If the laptop lives on a desk, consider using it without the battery where the manufacturer supports it, which removes heat from the equation entirely.
- Store the laptop at around half charge if it will sit unused for months, not full and not empty.

## What does not help

Leaving it plugged in permanently is not catastrophic on modern machines, but it does keep the cells full and warm. "Calibrating" by fully draining the battery is advice from the nickel battery era and does nothing for lithium cells. Battery "saver" apps that only dim the screen are mostly theatre.

## Knowing when to replace

Check the battery's design capacity against its current capacity in the system's battery report, once a year. When it falls below about 80 percent of the original, or the machine shuts down unexpectedly, a replacement restores most of the original runtime for a fraction of a new laptop."""),

dict(slug="digital-declutter", category="How-to", image="img-declutter",
 title="A Once-a-Year Digital Cleanup That Pays Off",
 excerpt="Old accounts, expired subscriptions and forgotten files are a quiet liability. An afternoon fixes it.",
 body="""Digital clutter is not just untidy. Old accounts hold personal data, forgotten subscriptions take money, and files nobody can find cost time every week. One focused afternoon a year keeps it from compounding.

## Start with subscriptions

Check your card and bank statements for recurring charges, and your app store's subscription list. Cancel anything you cannot explain in one sentence. Pay particular attention to free trials that converted, and to services you share with someone who stopped using them.

## Then the accounts

Old accounts are the real risk: they hold your data and they are rarely updated. Work through the list in your password manager and, for each one:

- Keep it if you use it, and make sure the password is unique and two-factor is on.
- Delete it if you do not. Most services have a delete-account option, sometimes buried in settings; search for "delete account" plus the service name.
- If you cannot delete it, change the password to something random, remove payment details and personal information, and leave it.

## Files

Do not reorganise everything. Instead:

- Search for files over 100 MB and decide about each one. Video and old installers are usually the bulk.
- Delete duplicates created by downloads and messaging apps.
- Move the archive you never open to an external drive, in one folder with the year on it.
- Check that your photos exist in two places, and that the second place is not the same account.

## The email inbox

Unsubscribe from everything you have not read in a year, then archive the rest. A mailbox is not a filing system; the search box is. Delete the folders you never open.

## Devices

- Update everything, then remove apps you have not opened in three months.
- Sign out of accounts on devices you no longer use, from the service's own "active sessions" page.
- Revoke access for apps you once connected to your main accounts: calendar tools, social logins, old integrations.

## Write down the result

Keep one short note, offline, listing the accounts that matter, where recovery codes live and which card pays for what. It takes ten minutes and it is the difference between a calm recovery and a week of guessing.

## Why bother

Because the alternative is discovering, at the worst moment, that your main email is recoverable only through a phone number you no longer have. One afternoon a year buys a lot of peace of mind."""),

dict(slug="ai-writing-at-work", category="AI", image="img-ai-writing",
 title="Using AI to Write at Work Without Losing Your Voice",
 excerpt="Assistants are useful for structure and speed, and dangerous for tone and facts. A working method that keeps both.",
 body="""Writing assistants are now inside mail clients, documents and chat tools, so the question is no longer whether to use them but how to use them without sounding like one.

## Where they genuinely help

- Structure. Ask for an outline before you write, then write it yourself. The outline is the part people stall on.
- Cutting. Paste a draft and ask what could be removed. Assistants are good at spotting repetition and padding.
- Rewriting for a different reader. The same message for a colleague and for a customer is a legitimate use.
- First drafts of routine messages: confirmations, scheduling, short updates.
- Translation and tone checks, especially in a second language.

## Where they cost you

- Voice. Generated prose has a recognisable rhythm: even paragraphs, hedged claims, no strong opinion. People notice, and it reads as distance.
- Facts. Assistants invent plausible specifics: names, dates, numbers, citations. Anything factual in the output needs a source you have checked.
- Judgement. A recommendation written by a tool has no stake in being right. The person who signs it does.
- Confidentiality. Pasting customer data, contracts or internal documents into a consumer tool may breach your employer's rules and your customers' trust.

## A method that works

1. Decide the point of the message in one sentence, yourself.
2. Draft it badly and quickly, in your own words.
3. Use the assistant to tighten, not to generate.
4. Read the result aloud. Anything you would not say is not your voice.
5. Check every fact, number and name.

## Keeping your voice

Keep a few of your own sentences in the final text, especially the opening and the closing. Do not accept a suggested rewrite wholesale; take the parts that are better and leave the rest. If a message is important, write it yourself and use the tool only for a final read.

## The disclosure question

Rules differ by workplace and by client. If the deliverable is judged on authorship, say what you used. If it is internal and routine, the tool is like a spell checker. When unsure, ask before you submit rather than after.

## The line worth holding

Use it to write faster, never to care less. The judgement, the facts and the relationship stay yours."""),
]
