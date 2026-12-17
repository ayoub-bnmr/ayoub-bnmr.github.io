POSTS = [
dict(slug="what-dns-does", category="Networking", image="img-dns",
 title="What DNS Does, and Why It Can Make Browsing Feel Slow",
 excerpt="Every link you click starts with a lookup most people never see. When that lookup is slow, everything feels slow.",
 body="""When you type an address into a browser, the first thing that happens is not a connection. It is a lookup. Computers route traffic by numeric address, and the name you typed has to be translated into one. That is the Domain Name System, and it sits in front of everything you do online.

## How the lookup works

Your device asks a resolver, usually run by your internet provider or by a public service, for the address behind a name. The resolver either has it cached or walks a chain of servers to find it. The answer comes back with a time to live, and every step in the chain caches it for that long.

The whole process usually takes tens of milliseconds. When it takes much longer, pages feel slow in a specific way: the delay happens before anything appears, and then the page loads normally.

## Signs that DNS is your bottleneck

- The first visit to a site is slow, but reloading the same page is fast.
- Some sites are slow while others are instant.
- Pages show "Resolving host" or "Waiting for" for a long time in the browser's status bar.
- Everything feels slow on every device on the network, including phones on Wi-Fi.

## What changing your resolver does

Switching to a fast public resolver can measurably reduce that first-visit delay. The change is made in your router's settings, or per device in the network settings, and it takes a minute. The larger providers publish their addresses; pick one with a presence near you.

Two things to know before switching:

- A different resolver sees your lookups. If privacy matters to you, choose a provider with a published no-logging policy, and understand that your internet provider can still see which addresses you connect to.
- Some networks, and some countries, intercept DNS. A change that appears to work may be silently ignored.

## What DNS is not

It is not a speed boost for downloading. Once the address is resolved, DNS has no further part in how fast data moves. If large downloads and video streams are slow, the problem is bandwidth, Wi-Fi signal or congestion, not DNS.

It is also not security. A malicious network can answer lookups with wrong addresses, which is why encrypted DNS exists and why certificate warnings matter. Encrypted DNS hides the lookup from the network between you and the resolver; it does not make a bad site good.

## A quick test

Open a site you have never visited, note how long the blank page takes, then reload it. If the first load is slow and the second is instant, DNS caching is doing its work and the resolver is the likely cause. If both are slow, look at your connection instead.

## The practical takeaway

DNS is a lookup service that either works invisibly or fails in a very specific, repeatable way. When browsing is slow in that way, change the resolver before you change anything else."""),

dict(slug="ai-study-tools", category="AI", image="img-study",
 title="AI Study Tools: Where They Help and Where They Fail",
 excerpt="AI assistants are genuinely useful for some kinds of studying and actively harmful for others. The split is predictable.",
 body="""AI assistants are now built into browsers, note apps and search engines, and students are using them whether or not their schools have a policy. The useful question is not whether to use them but which study tasks they improve and which they quietly damage.

## Where they genuinely help

- Explaining a concept a second way. A textbook gives one explanation. Asking for the same idea explained with a different analogy, or at a simpler level, is exactly what a tutor does and exactly what these tools are good at.
- Generating practice questions. Ask for ten questions on a chapter, answer them yourself, then ask for the answers separately. The generation is fast and the checking is where the learning happens.
- Summarising material you have already read. A summary is a review aid, not a substitute for reading, and it is reliable only when you can check it against the source.
- Translating and rephrasing. Turning dense academic prose into plain sentences is a real use, especially in a second language.
- Debugging your own reasoning. Explaining your answer and asking where the logic fails catches errors a reread does not.

## Where they actively hurt

- Writing the first draft. If a tool produces the text, you skip the part where you find out whether you understand the material. The essay looks fine and the exam exposes the gap.
- Producing citations. Assistants invent sources that look real: plausible authors, plausible journals, plausible page numbers. Never submit a citation you have not opened.
- Confident answers on niche topics. The more specific the question, the more likely a wrong answer arrives with no hedge at all. Numbers, dates, legal rules and medical details are the worst cases.
- Anything you cannot check. If you do not know enough to spot an error in the output, the output is not usable.

## A working method

Read the source first. Write your own summary from memory. Then use the assistant to check your summary against the material and to generate practice questions. Keep the assistant in the role of a checker, not a producer, and you keep the learning.

## The honesty test

Ask yourself whether you could defend the work in a conversation with no notes. If the answer is no, the tool did the work and you did not. That test is more useful than any policy, because it measures the thing that actually matters.

## What to check with your school

Policies vary widely and change often. Ask specifically about permitted uses, disclosure requirements and what counts as assistance. Getting a written answer before an assignment is easier than explaining afterwards."""),

dict(slug="photo-backup-plan", category="How-to", image="img-backup",
 title="A Photo Backup Plan That Survives a Lost Phone",
 excerpt="Cloud sync is not a backup. The difference matters the day the phone is lost, stolen or dropped in water.",
 body="""Most people believe their photos are backed up because they appear on a cloud service. Sync and backup are different things, and the difference shows up on the worst day.

## Sync versus backup

Sync means every change on your device is copied to the cloud, including deletions. If you delete a photo, it disappears everywhere. If your account is compromised and emptied, it empties on your phone too. Backup means an independent copy that a mistake on the device cannot reach.

You want both, and you want them to be independent.

## The three-copy rule, made practical

- Copy one: the phone itself.
- Copy two: a cloud service, set to keep photos even when deleted locally, or with a separate library that your phone does not control.
- Copy three: a local drive you plug in occasionally, or a second cloud account from a different provider.

Three copies sounds excessive until you count how often one of them fails: a forgotten password, a billing lapse, a corrupted upload, a stolen bag containing both phone and laptop.

## Set it up in an hour

1. Turn on automatic upload in your photo service. Check the setting that keeps uploads at full quality if you care about the originals.
2. Verify the backup actually works. Open the service on another device and find a photo taken this week.
3. Set up a second destination. A cheap external drive and a monthly reminder is enough. Copy the whole photo folder, then add new photos each month.
4. Write down your recovery details: which account, which email, and where the recovery codes are. A backup you cannot get into is not a backup.
5. Turn on two-factor authentication for the account holding the photos. Photo accounts are valuable, and they are a favourite target.

## The traps that catch people

- Shared albums and links. A link you shared can be the reason a photo is public. Check what is shared.
- Free-tier compression. Many services compress uploads unless you change a setting, and the compressed version replaces the original.
- "Optimise storage" features that remove originals from the phone without confirming the cloud copy exists.
- Deletion that propagates. Deleting a photo on the phone deletes it in the synced account. Use a service that offers a separate archive or a trash with a long retention period.

## Test the plan once a year

Restore a handful of photos to a different device, and open them. That single test catches expired accounts, changed passwords and uploads that silently stopped. It takes ten minutes and it is the only way to know the plan still works."""),

dict(slug="password-manager-basics", category="Security", image="img-password-manager",
 title="How a Password Manager Works and How to Start Safely",
 excerpt="The point of a password manager is not remembering less. It is having a different password for every account, without the effort.",
 body="""People reuse passwords because remembering dozens of unique ones is impossible. A password manager solves that by storing them encrypted and filling them in for you. The result is that every account can have a long, random, unique password that no other site's breach can expose.

## What it actually stores

An encrypted vault, unlocked by one master password or a biometric check. Inside: logins, notes, and often card details and identity documents. The vault file is encrypted on your device before it is synced, so the provider cannot read it. If you lose the master password and the recovery options, the data is gone. That is the design working as intended.

## The honest risk

The vault becomes the most valuable thing you own online. Everything hangs from it. Treat the master password as the single most important password you have: long, unique, memorised, and never reused anywhere. Turn on two-factor authentication for the manager account itself.

## Choosing one

- Pick a mainstream manager with a long track record and a published security design. Obscurity is not a feature here.
- Prefer one that works across your devices and browsers, and that can export your data. Export matters: it is how you leave if you ever want to.
- Check whether it supports passkeys, since that is where logins are heading.
- A built-in browser or phone keychain is a legitimate choice if you stay in one ecosystem. A dedicated manager is better if you switch devices or share some items with family.

## Starting safely

1. Install it, create the vault, and write the master password down on paper, stored somewhere physically safe, until you have memorised it.
2. Import from your browser, if it offers an export. This gives you a starting list to fix.
3. Work through your important accounts first: email, banking, work, social. Replace each password with a generated one. Do this over a week, not in one sitting.
4. Turn on two-factor everywhere it is offered, and store the recovery codes in the vault.
5. Delete the exported file from your downloads folder, and clear the browser's saved passwords once the manager has them.

## Habits that keep it useful

- Generate, never invent. Let the tool create a long random password.
- Never paste a password into a chat, a document or an email, including to yourself.
- Fill by the manager's autofill, and check the domain it is filling on. A phishing page gets nothing if the manager refuses to match it.
- Review the vault once a year and delete accounts you no longer use. An account you forgot about is an account you are not protecting."""),

dict(slug="raspberry-pi-uses", category="Hardware", image="img-raspberry-pi",
 title="What People Actually Use a Raspberry Pi For",
 excerpt="The single-board computer is famous and often bought for the wrong reason. These are the jobs it does well, and the ones it does badly.",
 body="""A Raspberry Pi is a complete computer the size of a card, priced low enough to buy on a whim. That combination produces a lot of unused boards in drawers, because the first project people try is usually the wrong one.

## What it is good at

- Small always-on services. A home file server, a print server, a DNS resolver for the whole house, a small web app. These run for months on a few watts and the board is more than fast enough.
- Automation and monitoring. Reading sensors, controlling relays, logging temperature, watching whether a service is up. The general-purpose input pins are the reason these boards exist.
- Media and retro gaming. A board with a decent graphics chip plays older games and serves video without complaint.
- Learning Linux and programming. A cheap machine you can break and reinstall is the best way to learn, and this is exactly that.
- Network-wide ad blocking and privacy tools, which run well on a small board.

## What it is bad at

- Being a desktop computer for daily use. It runs a browser, slowly. A used small-form-factor PC costs similar money and is many times faster.
- Anything needing a real graphics card. Local AI models, video transcoding at high resolution and modern games are out of reach.
- Heavy databases or many simultaneous users. The storage bus and memory are the limits, not the processor.
- Anything where a power cut is fatal. Cheap boards and cheap SD cards corrupt. Use a proper power supply and a solid-state drive.

## The costs people forget

The board is the cheapest part. You also need a power supply, a case, a storage card or drive, and often a heatsink. A kit that includes them is usually the better buy. Add a solid-state drive for anything holding data you care about, because SD cards fail, and they fail without warning.

## How to pick a project that sticks

Start with a job you actually want done, not with the hardware. Do you want the printer to work from every device in the house? Do you want a folder that every computer can reach? Do you want to see whether the internet connection dropped while you were out? Pick one of those, do it, and let it run for a month.

The board's real value is that it makes small, permanent computing cheap. A job that is too small for a server and too permanent for a laptop is exactly the job it does well."""),

dict(slug="smart-home-matter", category="Smart Home", image="img-smart-home",
 title="Matter and Thread: What Smart Home Buyers Should Know",
 excerpt="Two standards were supposed to end the smart home's compatibility mess. Here is what they fixed, and what still bites.",
 body="""Buying smart home devices used to mean picking a platform and living with it. A bulb that worked with one assistant did not work with another, and a hub was often required. Two standards, Matter and Thread, were meant to change that. They helped, but not in the simple way the marketing suggests.

## What Matter is

Matter is a common language for devices. A Matter-certified bulb, plug or sensor is supposed to work with any Matter-compatible hub or assistant. In practice, a Matter device pairs with a controller, and controllers can share devices with each other through a feature usually called multi-admin. When it works, you can use the same device from two ecosystems at once.

## What Thread is

Thread is a low-power wireless network that Matter devices often run on. It is not Wi-Fi and not Bluetooth: it is a mesh that needs a border router, a device that bridges Thread to your home network. Some smart speakers and hubs include one; without it, a Thread device cannot join your network.

The practical consequence: when you buy a Thread device, check that you already own a border router, or buy one. This is the most common reason a new sensor refuses to set up.

## What still bites

- Not every device supports every feature across ecosystems. Basic control travels well; advanced features often stay in the maker's app.
- Firmware updates frequently still require the manufacturer's app, even for Matter devices.
- Some products are labelled as compatible without being certified. Certification logos are worth checking against the standard's own product database.
- Older devices are not automatically Matter devices. Bridges exist, but they vary in quality.

## What to buy now

- Choose Matter-certified products for anything new, and check the certification listing.
- Prefer devices that also work over your normal Wi-Fi if you do not want to maintain a Thread network.
- Keep the number of ecosystems small. One main assistant plus one backup is easier to manage than four.
- Buy one device, set it up, and live with it for a week before buying ten of anything.

## The security angle

Every smart device is a small computer on your network with an update history. Prefer brands that publish firmware updates and support them for years, put smart devices on a separate Wi-Fi network if your router allows it, and be cautious with anything that requires a cloud account for basic local control.

## The honest summary

Matter and Thread made the smart home less painful. They did not make it plug-and-play. The buyer's checklist is still: certified, updatable, and works locally."""),

dict(slug="slow-windows-pc", category="How-to", image="img-windows-slow",
 title="A Slow Windows PC: Fixes Worth Trying Before a Reinstall",
 excerpt="Most slow machines are slow for one of five reasons. Work through them in this order and skip the reinstall.",
 body="""A computer that has become slow is rarely slow for a mysterious reason. There are a handful of causes, and they are findable in an afternoon. Reinstalling the system is the last resort, not the first, because it takes a day and often fixes nothing.

## Start with evidence, not fixes

Open Task Manager and look at the Performance and Startup tabs, then sort processes by processor, memory and disk. What you are looking for is a resource pinned near 100 percent while the machine is idle. That single observation tells you which of the causes below applies.

## Cause one: startup clutter

Dozens of programs launch at sign-in: updaters, launchers, tray utilities, chat apps. Each one takes memory and a slice of the processor. In Task Manager's Startup tab, disable everything you do not need in the first five minutes of the day. This is the highest-value five minutes of the whole exercise.

## Cause two: a failing or full drive

A hard drive that is dying makes everything slow, and a drive with under ten percent free space slows writes. Check free space first. Then check the drive's health with the system's disk tools. If the machine still has a mechanical hard drive, replacing it with a solid-state drive is the single biggest upgrade available, and it costs less than a new computer.

## Cause three: memory pressure

With too little memory, the system swaps to disk constantly and every click lags. Watch memory use while you work normally. If it sits above about 80 percent with your usual apps open, more memory is the fix, and it is often cheap on a desktop.

## Cause four: background maintenance and updates

Windows runs indexing, updates and antivirus scans in the background. A machine that is slow for twenty minutes after sign-in and fine afterwards is doing maintenance, not failing. Check the update history and the drive activity before assuming a fault.

## Cause five: malware and unwanted software

Browser toolbars, "cleaner" utilities and bundled programs that arrived with a free download all consume resources. Remove anything you do not recognise. Be careful with registry cleaners and optimisers: they rarely help and sometimes break things.

## The order to do it in

1. Disable unnecessary startup programs.
2. Free up drive space to at least fifteen percent.
3. Check drive health, and replace a mechanical drive with a solid-state one.
4. Add memory if usage stays above 80 percent.
5. Remove unknown software.
6. Update the system and drivers.

## When a reinstall is right

If the machine is clean of junk, has enough memory and a healthy solid-state drive, and still feels slow, a clean install is reasonable. Back up your files first, and note the programs you actually use, because reinstalling is also a good moment to stop installing things you never open."""),

dict(slug="free-software-alternatives", category="Software", image="img-free-software",
 title="Free Software That Replaces Paid Subscriptions",
 excerpt="Subscriptions add up quietly. These categories have genuinely good free options, and these are the places they fall short.",
 body="""A stack of small subscriptions is easy to build and hard to notice. Some categories have free software that is genuinely as good as the paid version, and some do not. Knowing which is which saves money without costing you work.

## Office documents and spreadsheets

Free office suites open and save the standard formats and cover ordinary writing, spreadsheets and presentations. Where they fall short is complex documents with heavy formatting, macros built for a specific paid product, and collaborative editing with people who use something else. For personal use and simple work, they are enough.

## Photo editing

Free image editors handle cropping, colour, layers and retouching. What paid tools add is usually a specific workflow: raw processing, batch automation, or a library that syncs across devices. If you edit a handful of photos a month, the free option is fine. If you edit for a living, the paid tool is probably cheaper than your time.

## Notes and documents

Free note apps cover writing and syncing. The paid advantage is usually team features and long-term storage. The trap with any note app is export: choose one that can export everything to plain files, so leaving later is possible.

## Passwords

Free tiers of password managers are usually enough for one person on one or two devices. Paid tiers add sharing, more devices and breach monitoring.

## Design and video

Free design tools cover social posts and simple layouts. Free video editors handle cutting, titles and basic colour. Both categories have a real ceiling: professional templates, stock libraries, effects and multi-track workflows are where the paid tools earn their money.

## Music, books and media

Streaming is where "free" usually means advertising or a limited library, and where the legal options are narrow. This is not a category where a free alternative is hiding; it is a category where you decide what the subscription is worth to you.

## The hidden cost of free

- Time. Free tools often need more steps to do the same job.
- Ads or upsells inside the tool.
- Export limits. Check that you can get your work out in a standard format before you invest months in it.
- Support. There is none, which matters only when something breaks badly.

## A sensible approach

List what you actually pay for, then cancel one thing a month and try the free alternative for thirty days. If the free tool costs you more than the subscription saved, go back. That experiment is more useful than any list of recommendations, including this one."""),

dict(slug="what-vpn-does", category="Security", image="img-vpn",
 title="What a VPN Does, and What It Does Not",
 excerpt="A VPN moves trust from your network to a company. That is the whole trade, and it decides whether you need one.",
 body="""VPN marketing promises privacy, security and speed. The technical reality is narrower and easier to reason about: a VPN encrypts traffic between your device and the VPN server, and sends it onward from there. Everything else follows from that.

## What it genuinely does

- Hides your traffic from the local network. On hotel, airport and cafe Wi-Fi, the network operator can see which sites you visit. With a VPN, they see only the encrypted tunnel.
- Changes the apparent location. Sites see the VPN server's address, which matters for region-locked content and for services that restrict where you can use them.
- Hides your address from the sites you visit. They see the VPN provider instead of your home connection.

## What it does not do

- It does not make you anonymous. Your VPN provider can see your traffic, and it knows which account paid. Logins, browser fingerprints and cookies identify you regardless of the address you appear from.
- It does not stop tracking inside a browser. Cookies and scripts work the same way through a tunnel.
- It does not protect against malware, phishing or a bad download.
- It does not usually make a connection faster. Encryption and an extra hop add overhead; it can be faster on a throttled mobile network, and slower almost everywhere else.

## The trust question

Before the VPN, your internet provider sees your traffic. After it, the VPN provider does. That is a change of who you trust, not the removal of trust. Judge the provider accordingly: who owns it, where it is based, what it logs, whether an independent audit has verified the logging policy, and whether it has been honest about incidents.

Free VPNs deserve particular caution. Running servers costs money, and a free service has to pay for them somehow: advertising, selling aggregated data, or worse. A free tier from a paid provider with a clear policy is a different thing from a free app with an unclear owner.

## When a VPN is worth it

- You use public Wi-Fi regularly and want the local network out of your traffic.
- You travel and need your home region's services, or the reverse.
- Your internet provider throttles specific traffic, and a tunnel avoids that.
- You want your home address hidden from the sites you visit.

## When it is not

On your own trusted home network, doing ordinary things, a VPN adds cost and complexity for little gain. If your goal is privacy from advertisers, a browser that blocks tracking scripts does more. If your goal is security, updates and two-factor authentication do more.

## The practical summary

A VPN is a useful tool with a specific job: moving who can see your traffic. Buy it for that job, from a provider whose logging policy you can check, and expect nothing beyond it."""),

dict(slug="usb-c-cables", category="Hardware", image="img-usb-c",
 title="Why Some USB-C Cables Are Slow: How to Pick the Right One",
 excerpt="The connector is the same on every cable. What is inside varies enormously, and the label rarely tells you.",
 body="""USB-C was meant to end cable confusion. It made it worse, because the connector shape says nothing about what a cable can do. Two cables that look identical can differ by a factor of forty in data speed and by a hundred watts in charging.

## The three things a cable carries

- Power. From a few watts up to the highest charging rates, depending on the cable's internal wiring and the electronics in it.
- Data. From slow legacy speeds to very high throughput, depending on the cable's construction and length.
- Video and other alternate modes. A cable may carry a display signal or may not carry any.

A cheap cable often supports charging only. It will charge a phone and fail silently when you connect a monitor.

## How to read a cable's capability

Labels are inconsistent, so use these rules:

- Cables rated for high power are usually marked with the wattage or current. A cable marked for 100 watts or more has the necessary internal wiring.
- Cables rated for high data speed are usually short, thicker, and marked with a speed. Passive cables over about a metre often cannot sustain the highest speeds.
- A cable that came with a device is usually tuned for that device: a charger cable may carry power well and data poorly.
- Certified cables from known brands cost more because the certification and the wiring cost money. That is the price of not guessing.

## Practical pairings

- Charging a laptop: buy a cable rated for the laptop's charger wattage, and check the charger's rating too. A cable and charger pair only delivers the lower of the two.
- Connecting an external drive: buy a cable rated for the drive's speed. A fast drive on a slow cable performs like a slow drive.
- Driving a monitor: buy a cable explicitly rated for video, and check which alternate mode your device supports.
- Phone charging: any certified cable works, and a damaged one should be replaced rather than repaired with tape.

## The failure mode to watch for

Cables fail at the connector, usually after being bent while plugged in. A cable that charges only at an angle, or that disconnects when moved, is a fire risk and a data-loss risk. Replace it. Do not use a cable with a visibly damaged end, and do not buy the cheapest multi-pack you can find for a device you care about.

## The rule of thumb

Keep two good cables: one rated for power, one rated for data. Label them. Buy certified, and buy from a brand that publishes the specification rather than one that prints "fast charging" and nothing else."""),
]
