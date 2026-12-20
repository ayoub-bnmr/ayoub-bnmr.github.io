POSTS = [
dict(slug="account-hacked-first-hour", category="Security", image="img-account-hacked",
 title="Your Account Was Hacked: What to Do in the First Hour",
 excerpt="The order matters. Lock the intruder out, then check what they changed while they still had access.",
 body="""An account takeover is usually discovered by accident: a password that no longer works, a login alert you did not cause, or a friend asking why you sent them a link. What you do in the next hour decides whether it stays an annoyance or becomes a financial problem.

## 1. Get back in, from a device you trust

Reset the password from a computer or phone you believe is clean. If you are reading this on the device that may be compromised, use another one. Run a scan before you type any password into a machine you are unsure about.

## 2. End every other session

Changing a password does not always log out sessions that are already open. Every major provider has a page listing active devices and sessions. Find it, and sign out everything except the device in your hand. On Google it is under security, on Microsoft under recent activity, on Apple under devices.

## 3. Check the recovery route

The first thing an attacker changes is the way back in: the recovery email, the recovery phone number, the security questions. Open the account's security settings and confirm every recovery detail is yours. If a recovery address was added that you do not recognise, remove it and change the password again afterwards.

## 4. Look for quiet changes

An intruder who expects to be caught sets up a way back before you notice:

- Forwarding rules that copy your mail to another address.
- Filters that hide password-reset emails from your inbox.
- App passwords or "connected apps" that keep working after a password change.
- Delegated access to a mailbox or calendar.

Each of these has its own settings page. Check them, remove anything unfamiliar, and note the timestamps so you can tell the provider what happened.

## 5. Check money and identity

If the account had a card attached, look at the last few days of activity. If it held documents, tax details or identity papers, assume they were copied and plan accordingly: tell your bank, watch for new accounts opened in your name, and keep records of the report you make.

## 6. Tell the people who trust you

If the account messaged contacts, tell them plainly and quickly, because the next message from a lookalike address will be believed. A short note beats a warning after the damage.

## 7. Then make it not happen again

Two changes cover most of the risk. A unique password for that account, stored in a password manager, so a leak elsewhere cannot be reused here. And two-factor authentication through an app or a hardware key rather than SMS, because text messages can be redirected by a carrier support agent who is talked into it.

## What not to spend time on

Do not argue with the attacker, do not click the "secure your account" link in the email that told you about the breach, and do not pay for a removal service that promises to delete your data. None of it changes the account state. The settings pages do.

## If you cannot get back in

Use the provider's account recovery flow immediately rather than repeatedly guessing. If it fails, report the takeover: providers have a process for a hijacked account and it works better when you can supply dates, the last known password and any recovery details you remember. Time matters here, so start it the same day.""".replace("1. Get back in, from a device you trust", "## 1. Get back in, from a device you trust").replace("2. End every other session", "## 2. End every other session").replace("3. Check the recovery route", "## 3. Check the recovery route").replace("4. Look for quiet changes", "## 4. Look for quiet changes").replace("5. Check money and identity", "## 5. Check money and identity").replace("6. Tell the people who trust you", "## 6. Tell the people who trust you").replace("7. Then make it not happen again", "## 7. Then make it not happen again").replace("What not to spend time on", "## What not to spend time on").replace("If you cannot get back in", "## If you cannot get back in")),

dict(slug="phone-hotspot-tips", category="How-to", image="img-hotspot",
 title="Phone Hotspot: Make It Faster and Stop It Draining the Battery",
 excerpt="A hotspot is a small radio doing two jobs at once. A few settings decide whether it is usable or painful.",
 body="""A phone hotspot is the internet connection of last resort, and it works better than most people expect once two settings are right: where the phone sits, and which band it uses.

## Put the phone where the signal is

The hotspot shares whatever signal the phone has. If the phone is on a desk in a back room with one bar, the laptop connected to it inherits that. Put the phone near a window on the side of the building that faces the mast, and check the signal bars before you connect anything. Moving the phone a metre can change the speed more than any setting.

## Use the 5 GHz band if the option exists

Most hotspots offer 2.4 GHz and 5 GHz. The 2.4 GHz band travels further but is crowded, and the hotspot sits right next to a busy band. 5 GHz is faster and less congested at short range, which is the usual case when the laptop is on the same table. Try 5 GHz first and fall back to 2.4 GHz only if the laptop keeps dropping the connection.

## Treat the battery as the real limit

A hotspot keeps the cellular radio transmitting continuously, which is the most power-hungry thing a phone does. Expect the battery to fall quickly, and expect the phone to get warm. Two practical rules:

- Keep it plugged in while it works. Charging while the radio runs hot is not ideal, so take the case off and keep it out of the sun.
- Turn the hotspot off the moment you are done. The setting that leaves it on "until turned off" quietly drains a phone in a bag.

## Set a real password and watch who joins

Use WPA2 or WPA3 with a password long enough that it cannot be guessed, and check the connected-devices list the first time you use it. An open hotspot is someone else's free connection and, on some carriers, someone else's data allowance.

## Know your data limit

Hotspot use often comes out of a separate allowance from phone browsing, and some plans throttle it hard after a threshold. Check the plan before you plan a workday on it. If the phone shows a hotspot data counter, reset it at the start of each billing period so the number means something.

## USB tethering is usually better for a laptop

If the laptop can plug in, use USB tethering instead of Wi-Fi. It is faster, it charges the phone at the same time, and it avoids the radio working twice. The option is in the same menu as the hotspot on both Android and iPhone.

## When it is slow anyway

If the laptop is fine on other networks and slow on the hotspot, the limit is the mobile signal or the plan, not the phone. Test the phone's own speed with the hotspot off. If the phone alone is slow, no hotspot setting will fix it.

## The short version

Phone near a window, 5 GHz, plugged in, password set, off when finished, and USB tethering when the laptop can use it. That is the whole of it.""".replace("Put the phone where the signal is", "## Put the phone where the signal is").replace("Use the 5 GHz band if the option exists", "## Use the 5 GHz band if the option exists").replace("Treat the battery as the real limit", "## Treat the battery as the real limit").replace("Set a real password and watch who joins", "## Set a real password and watch who joins").replace("Know your data limit", "## Know your data limit").replace("USB tethering is usually better for a laptop", "## USB tethering is usually better for a laptop").replace("When it is slow anyway", "## When it is slow anyway").replace("The short version", "## The short version")),

dict(slug="video-call-lag", category="Networking", image="img-video-call",
 title="Why Video Calls Lag and Which Fix Actually Helps",
 excerpt="Most lag is upload, not download. Testing the wrong number sends people buying hardware they do not need.",
 body="""Video calls freeze, drop to a blurry grid, or turn voices into robots. The cause is usually one of three things, and they are told apart by a single test.

## Upload matters more than download

Broadband is sold on download speed, but a video call sends as much as it receives: your camera feed goes out on the upload. An asymmetric line with fast downloads and a thin upload will struggle with video while a speed test still looks impressive.

Run a speed test and read the upload figure. For one person on a video call, a few megabits up is comfortable. For a household where two people are on calls and someone is backing up photos, the upload is the first thing to saturate.

## Test the line under load, not when it is idle

A speed test on a quiet network tells you the ceiling. Lag happens when the line is busy. Start a call, or a large upload, and then ping a public address continuously. If the ping time jumps from tens of milliseconds to hundreds while the line is busy, you have bufferbloat: the router is queuing too much data and adding delay to everything.

The fix is in the router: enable smart queue management or QoS if it offers it, or set the upload limit slightly below the measured maximum so the queue never fills. Where the router has no such setting, replacing it is often cheaper than upgrading the plan.

## Wi-Fi is the second suspect

A call that is fine by cable and poor over Wi-Fi points at the wireless link, not the internet. Distance, walls and neighbouring networks all matter. The 5 GHz band helps at short range; a mesh node in the same room as the desk helps more than a faster plan.

## Turn the video down before buying anything

Most call apps let you lower the outgoing resolution or turn off HD video. On a thin upload that single setting fixes the stutter, because it cuts the data the call needs by a large factor. Audio takes very little bandwidth, so a voice-only call works on connections that cannot carry video at all.

## Close the upload hogs

Photo backup, cloud sync, game updates and file sharing all compete for the same upload. On a call, pause them. This is the cheapest fix there is and it is skipped constantly.

## When the problem is the other end

If your connection tests clean under load and the call still breaks up while others on the same call are fine, the problem may be at the far end or on the service's servers. Ask whether everyone dropped at once. A single participant with a bad line degrades the whole call on some platforms.

## A short order of work

Measure the upload speed. Measure the ping while the line is busy. Try a cable. Turn off HD video. Pause backups. Only then consider new hardware, and if you do, put the money into the router rather than a faster plan you cannot use.""".replace("Upload matters more than download", "## Upload matters more than download").replace("Test the line under load, not when it is idle", "## Test the line under load, not when it is idle").replace("Wi-Fi is the second suspect", "## Wi-Fi is the second suspect").replace("Turn the video down before buying anything", "## Turn the video down before buying anything").replace("Close the upload hogs", "## Close the upload hogs").replace("When the problem is the other end", "## When the problem is the other end").replace("A short order of work", "## A short order of work")),

dict(slug="monitor-specs-explained", category="Hardware", image="img-monitor-specs",
 title="Monitor Specs Explained: Resolution, Refresh Rate and Panel Type",
 excerpt="The box lists numbers that matter and numbers that sell. Here is which is which when you choose a screen.",
 body="""A monitor is the part of a computer you look at for years, and the spec sheet is written to make every model sound fast. Four numbers decide most of the experience.

## Resolution only means something with size

A 27-inch screen at 1080p looks coarse because the pixels are large; the same resolution on a 22-inch screen looks fine. What matters is pixel density. At a normal desk distance, roughly 110 pixels per inch is sharp and 160 is very sharp.

Higher resolution costs performance: a 4K screen makes the graphics card work four times as hard as 1080p. On a laptop or an older desktop, a 1440p screen is often the better balance.

Operating systems scale the interface, so a high-density screen does not make text tiny. Check that the apps you use handle scaling well, especially older Windows programs.

## Refresh rate is about motion, not speed of work

60 Hz redraws the screen 60 times a second; 120 Hz and 144 Hz redraw more often. The difference is obvious when scrolling text and moving a cursor, and it matters for games. For documents and email it is pleasant but not essential, and it costs more.

Be careful with response time figures. The number on the box is measured under conditions the manufacturer chooses, and cheap panels often show smearing that the figure hides. Reviews that measure real motion are worth more than the label.

## Panel type decides contrast and colour

- IPS: accurate colour and wide viewing angles, weaker blacks. The safe choice for work and photo editing.
- VA: much deeper blacks and higher contrast, slower motion and colour shift at angles. Good for film and dark rooms.
- TN: fast and cheap, poor angles and colour. Mostly for budget gaming screens.
- OLED: per-pixel light, perfect blacks, excellent motion; risk of permanent marks from static elements and a higher price.

## Brightness decides whether you can use it

A screen that looks fine in a shop can be unusable next to a window. Look for a brightness figure of at least 300 nits for an ordinary room, and more if the desk faces daylight. HDR labels on budget monitors usually mean the screen accepts an HDR signal, not that it can display one convincingly.

## Ports and the stand are part of the price

Check which cable the screen needs for its full resolution and refresh rate. Some budget 4K screens only reach 4K over DisplayPort, and the HDMI port is limited. A USB-C port that charges a laptop can remove a whole power supply from the desk.

The stand matters more than people expect: height adjustment and tilt decide whether your neck hurts in a year. If the stand is fixed, confirm the screen has a standard mounting pattern so you can replace it.

## What to spend on

For office work: a 27-inch 1440p IPS panel with a height-adjustable stand. For photo or video work: the same, with a review that measures colour accuracy. For gaming: high refresh rate first, resolution second. For film in a dark room: a VA or OLED panel with good contrast.""".replace("Resolution only means something with size", "## Resolution only means something with size").replace("Refresh rate is about motion, not speed of work", "## Refresh rate is about motion, not speed of work").replace("Panel type decides contrast and colour", "## Panel type decides contrast and colour").replace("Brightness decides whether you can use it", "## Brightness decides whether you can use it").replace("Ports and the stand are part of the price", "## Ports and the stand are part of the price").replace("What to spend on", "## What to spend on")),

dict(slug="browser-tabs-memory", category="Software", image="img-browser-tabs",
 title="Why Dozens of Tabs Slow Your Laptop, and What to Do About It",
 excerpt="Tabs are not free. Each one holds a page, its scripts and its images in memory, even when you are not looking at it.",
 body="""A browser with forty tabs open feels like a slow laptop. It is not the disk and it is usually not the processor: it is memory, and the way modern pages use it.

## Every tab is a program

Browsers run each tab in its own process so that one broken page cannot take down the rest. That isolation has a price: each tab carries its own copy of the browser engine, its own scripts, its own images. A plain article costs tens of megabytes. A web app with a chat widget, a video player and analytics costs several times that.

## Some sites are simply expensive

Social networks, mail clients, dashboards and anything that updates in real time keep working in the background. Ten of those tabs can use more memory than everything else on the machine. An article you have not scrolled to in two days is not the problem; the app you keep open is.

## Measure instead of guessing

Every major browser has its own task manager, which shows memory and processor use per tab and per extension. Open it, sort by memory, and look at the top five. That answers the question in ten seconds, and it is usually a surprise: a single forgotten tab from a heavy site outweighs twenty articles.

Extensions appear in the same list. A dozen extensions, each with a content script running on every page, add up quietly.

## What actually helps

- Let the browser sleep unused tabs. Chrome, Edge, Firefox and Safari all have a setting that suspends tabs you have not touched; it frees memory and reloads them on click.
- Close the apps, not the articles. Bookmark or save the pieces you mean to read and close them.
- Group tabs instead of stacking them. Collapsed groups still hold memory, but they stop you opening the same page three times.
- Remove extensions you cannot name a use for, then restart the browser.
- Use the reader view for long articles. It strips the page down to text, which cuts memory use on ad-heavy sites.

## When more memory is the answer

If the browser task manager shows the machine at its limit while you work, and the laptop has soldered memory that cannot be upgraded, a new machine with more memory is the real fix. If the memory is a slot, upgrading is cheap and effective. Check actual usage before buying: a laptop that is slow with half its memory free has a different problem, often a failing disk or a background process.

## The habit that saves the most

Treat tabs as a desk, not a cupboard. Keep what you are working on open, save the rest, and let the browser sleep the rest. The machine gets faster and the work gets clearer, which is the larger benefit.""".replace("Every tab is a program", "## Every tab is a program").replace("Some sites are simply expensive", "## Some sites are simply expensive").replace("Measure instead of guessing", "## Measure instead of guessing").replace("What actually helps", "## What actually helps").replace("When more memory is the answer", "## When more memory is the answer").replace("The habit that saves the most", "## The habit that saves the most")),

dict(slug="ai-meeting-notes", category="AI", image="img-ai-meeting",
 title="AI Meeting Notes: What to Check Before You Trust the Summary",
 excerpt="Automatic notes are useful drafts, not records. Names, numbers and decisions are where they fail.",
 body="""Recording a meeting and letting a tool write the notes saves real time. It also produces a confident document that can be wrong in ways nobody notices until the work goes sideways.

## What the tools do well

A transcript captures the shape of a conversation reliably: who spoke, roughly when, what was on the agenda. A summary of a discussion is usually a fair outline. If you need to remember what was covered, that is already valuable.

## Where they fail

- Names. Unusual names, two people with similar names, and anyone who joins by phone are frequently wrong. A wrong owner on an action item is worse than no owner.
- Numbers. Dates, quantities, prices and deadlines are misheard often, and a summary repeats the error without hesitation.
- Decisions. "We are not doing this yet" and "we are doing this next" differ by one word and one comma of context. Summaries flatten nuance.
- Tone. A concern raised in passing becomes a stated objection, or the reverse.

## The check that takes two minutes

Read the action items against the transcript, not against your memory. For each item: is the owner named correctly, is the deadline the one that was said, is the action what was actually agreed. Then read the decisions section and confirm each one appears in the transcript in those terms. Anything that does not trace back gets corrected before the notes are shared.

## Consent and where the audio goes

Recording people without telling them is a bad habit and, in some places, a legal problem. Say at the start that the meeting is being recorded and summarised, and give people a chance to object. Then check the tool's settings: is audio stored, for how long, is it used to train models, who in the organisation can read transcripts. For a call with a client, that question is theirs to ask, so have the answer ready.

## Keep a human record where it counts

For anything contractual, financial, medical or disciplinary, the summary is not the record. A short set of minutes written by a person, circulated and corrected, is still the safer document. Use the AI summary as the draft you edit, never as the version of record.

## What to do with the transcript afterwards

Transcripts pile up and become a privacy liability: they contain candid remarks that were never meant to be searchable. Set a retention period, delete recordings once the notes are agreed, and keep transcripts out of shared drives unless there is a reason for them to be there.

## A workable routine

Announce the recording. Let the tool transcribe. Fix the names and numbers by hand. Check every action item against the transcript. Send the corrected notes the same day, with the recording deleted a week later. That keeps the time saved and drops most of the risk.""".replace("What the tools do well", "## What the tools do well").replace("Where they fail", "## Where they fail").replace("The check that takes two minutes", "## The check that takes two minutes").replace("Consent and where the audio goes", "## Consent and where the audio goes").replace("Keep a human record where it counts", "## Keep a human record where it counts").replace("What to do with the transcript afterwards", "## What to do with the transcript afterwards").replace("A workable routine", "## A workable routine")),

dict(slug="sim-swap-protection", category="Security", image="img-sim-swap",
 title="SIM Swaps: How They Happen and the Setting That Blocks Them",
 excerpt="If your phone number is the key to your accounts, whoever controls the number controls the accounts.",
 body="""A SIM swap is a takeover that starts at the phone company, not at your password. Someone persuades a carrier to move your number onto a SIM they hold, and from that moment your calls and texts arrive on their phone.

## Why it works

Password resets and two-factor codes are still delivered by text message on most accounts. Once the number moves, every one of those codes goes to the attacker. They then reset the password on your email, and from the email they reach everything else.

The hard part is not technical. It is a support agent under time pressure, a caller with your name, date of birth and address, and a story about a lost phone.

## The signs

- Your phone loses service in a place where it normally works, and does not come back after a restart.
- You get a message from the carrier confirming a SIM change or a port request you did not make.
- Password reset emails arrive that you did not ask for.

If two of those happen together, act immediately rather than waiting to see.

## The setting that blocks it

Most carriers offer a lock on the account: a PIN or passcode that must be given before any SIM change, port or number move. It is sometimes called a port freeze, a transfer lock or an account PIN. Ask for it explicitly, set a PIN that is not your birth date, and ask what the procedure is if you legitimately need to change SIM.

This is a phone call, not a form. Say the words "I want a port freeze and an account PIN on my number" and ask them to confirm it is active.

## Move the important accounts off SMS

The lock reduces the risk; it does not remove it. For email, banking and any account that can reset the others:

- Use an authenticator app or a hardware security key instead of text messages.
- Keep backup codes somewhere offline, not in the mailbox they unlock.
- Remove the phone number as a recovery option where the provider allows it.

Email comes first. Almost every other account resets through it.

## If it happens

Call the carrier from another phone and ask them to restore your number and lock the account. Then change the password on your email, then on financial accounts, then on everything that shares that email. Check for forwarding rules and new recovery addresses, and tell your bank that your number was taken over.

## The realistic position

A port freeze plus app-based two-factor removes most of the value of a SIM swap. Neither is difficult, and both take an afternoon to set up once.""".replace("Why it works", "## Why it works").replace("The signs", "## The signs").replace("The setting that blocks it", "## The setting that blocks it").replace("Move the important accounts off SMS", "## Move the important accounts off SMS").replace("If it happens", "## If it happens").replace("The realistic position", "## The realistic position")),

dict(slug="phone-insurance-worth", category="Buying", image="img-phone-insurance",
 title="Phone Insurance and Extended Warranties: When They Actually Pay",
 excerpt="Two different products are sold as protection. One covers faults, the other covers accidents, and the maths differs.",
 body="""Phone insurance, extended warranties and carrier protection plans are sold in the same breath as a new phone. They are not the same thing, and whether either is worth it depends on arithmetic you can do in a minute.

## Warranty and insurance are different

A warranty covers manufacturing faults: the phone stops charging, a speaker dies, the screen fails without damage. In most countries a statutory warranty covers this for one or two years at no cost, which means an extended warranty is often paying for a period you already have.

Insurance covers accidents and theft: a dropped phone, a cracked screen, a phone taken from a bag. That is a real risk the warranty does not touch.

## Read the excess before the premium

Every claim carries a deductible, sometimes called an excess. Compare it with the cost of the repair you would claim for. If a screen repair costs less than the excess, the policy pays nothing for the most common accident, and the premium bought you nothing that month.

Add up the monthly premium over two years and compare it with one repair. For a mid-range phone, the premiums often exceed the repair. For an expensive phone, they can be cheaper than a single screen replacement.

## What is usually excluded

- Cosmetic damage that still works.
- Water damage, on some policies, or damage from a phone that was already damaged.
- Loss without a police report.
- Phones that were bought used, unless the policy says otherwise.
- Repairs done by anyone other than an approved shop.

A replacement phone is often refurbished, not new. Check whether that matters to you before you claim.

## Cheaper cover you may already have

Home contents insurance sometimes covers phones away from home, for a lower premium. Some cards cover a new purchase for a limited period. Your bank account may include phone cover as a package benefit. Check these before buying a standalone policy, because paying twice for the same risk is common.

## When it makes sense

Insurance is for losses you could not absorb. If replacing the phone tomorrow would be a genuine financial problem, a policy with a sane excess is reasonable. If you could replace it without changing your month, self-insuring usually wins: put the premium aside instead and keep a case on the phone.

## The decision in one line

Extended warranty: usually redundant with a statutory warranty. Insurance: worth it for an expensive phone you could not replace easily, not worth it if the excess is close to the repair cost or you already have cover elsewhere.""".replace("Warranty and insurance are different", "## Warranty and insurance are different").replace("Read the excess before the premium", "## Read the excess before the premium").replace("What is usually excluded", "## What is usually excluded").replace("Cheaper cover you may already have", "## Cheaper cover you may already have").replace("When it makes sense", "## When it makes sense").replace("The decision in one line", "## The decision in one line")),

dict(slug="wipe-phone-before-selling", category="How-to", image="img-wipe-phone",
 title="Selling or Giving Away a Phone: The Wipe That Actually Erases You",
 excerpt="A factory reset is not enough on its own. The order of steps decides whether the next owner gets your accounts.",
 body="""Handing on an old phone is straightforward if the order is right, and quietly risky if it is not. Two things go wrong: the next owner cannot set the phone up because it is still locked to your account, or your data survives because the reset was done in the wrong sequence.

## First: get your data off

Back up photos, messages and app data before touching anything, and check the backup by opening it on another device. A backup you have never restored is a hope, not a copy. Once you are sure, note the accounts you will need to sign out of: the main account, banking, messaging, and anything with a payment card.

## Second: sign out of the account that locks the device

Both iPhone and Android tie the phone to an account that survives a factory reset. That protection is what stops a thief from using a stolen phone, and it will stop your buyer too.

On iPhone: turn off Find My, which asks for your Apple account password and removes the activation lock. On Android: remove your Google account from the device, and check for a manufacturer account or a carrier lock as well. Do this before the reset, not after.

## Third: the reset

Use the reset inside the phone's settings, not a key combination. It removes the encryption key that protects the storage, which is why a modern phone does not need a shredder: after a proper reset the data is unreadable even if someone images the chip.

On an older phone, or one with a removable card, encryption may not be on. Check the storage settings, and if in doubt, fill the phone with a large file and reset again. It is slow and rarely needed now, but it is the answer for old hardware.

## Fourth: the physical bits

Remove the SIM card and any memory card. Transfer or remove the eSIM, which lives inside the phone: ask your carrier to move the number to your new device first, or the line goes with the phone. Take the case and screen protector off if you are selling them separately, and clean the screen.

## Fifth: check what still lists the device

Your account's device list still shows the old phone. Remove it. Paired watches and earbuds need to be unpaired, and a smartwatch that stays paired to a phone you no longer own is a nuisance for the next person.

## Before you hand it over

Turn the phone on and confirm it reaches the first setup screen and asks for a new account, not yours. That is the only real proof the wipe worked. Then photograph the phone and its serial number for your own records if you are posting it.

## If you are giving it to a family member

Do the same steps, then set it up together with their account, so the transfer is finished rather than half done.""".replace("First: get your data off", "## First: get your data off").replace("Second: sign out of the account that locks the device", "## Second: sign out of the account that locks the device").replace("Third: the reset", "## Third: the reset").replace("Fourth: the physical bits", "## Fourth: the physical bits").replace("Fifth: check what still lists the device", "## Fifth: check what still lists the device").replace("Before you hand it over", "## Before you hand it over").replace("If you are giving it to a family member", "## If you are giving it to a family member")),

dict(slug="camera-storage-privacy", category="Smart Home", image="img-camera-storage",
 title="Home Cameras and Doorbells: Where the Footage Lives and Who Can See It",
 excerpt="Two cameras with the same lens differ mostly in where the video goes. That choice decides privacy, cost and what happens in an outage.",
 body="""A home camera is a lens with a decision attached: does the footage stay in the house or go to a company's servers? That decision drives the price, the subscription and how much you are trusting someone else.

## Local storage

Some cameras write to a memory card or to a recorder in the house. There is no monthly fee, footage stays on your property, and it keeps recording when the internet drops. The trade is that you have to reach the card or the recorder to see it, and a thief who takes the recorder takes the evidence.

This is the right choice if you want no subscription and no third party holding video of your family.

## Cloud storage

Cloud cameras are easier: the app works from anywhere, clips survive a stolen camera, and notifications are smarter. They also usually require a subscription for anything beyond a live view, and the video sits on a server you do not control.

Before buying, read three things: how long clips are kept on the free tier, what the subscription costs per camera, and whether the manufacturer states that footage is encrypted at rest and not used for anything else. "End-to-end encrypted" is a specific claim worth looking for; it means the company cannot watch the stream.

## The account is the weak point

A camera account with a weak password is a live video feed to your living room. Use a unique password, turn on two-factor authentication, and check the app for a list of devices with access and any shared links. Sharing a clip by link often creates a URL that anyone holding it can open, indefinitely.

## Put cameras on their own network

If the router supports a guest network, put cameras and doorbells on it. They then cannot reach your laptop or phone on the main network, and a compromised camera has nowhere to go. It also makes it easy to see which devices are cameras.

## Placement and other people

Point cameras at your own property. A camera that films a neighbour's window or a shared corridor is a problem whatever the law where you live, and audio recording is restricted in many places. Tell visitors and household members that a camera is there, and think twice before putting one where employees or guests are filmed without knowing.

## Retention and the boring maintenance

Keep clips for as long as you need them and no longer: a month is plenty for most homes. Install firmware updates, because camera firmware has a history of security holes. And check what happens when the internet is down: a local-recording camera keeps filming, a cloud-only one usually does not.

## A sensible default

A local-recording camera for the door, a cloud camera only where you need to see it remotely, a separate network, two-factor on the account, and a retention period you chose rather than the default. That covers the security without paying for footage you will never watch.""".replace("Local storage", "## Local storage").replace("Cloud storage", "## Cloud storage").replace("The account is the weak point", "## The account is the weak point").replace("Put cameras on their own network", "## Put cameras on their own network").replace("Placement and other people", "## Placement and other people").replace("Retention and the boring maintenance", "## Retention and the boring maintenance").replace("A sensible default", "## A sensible default")),
]
