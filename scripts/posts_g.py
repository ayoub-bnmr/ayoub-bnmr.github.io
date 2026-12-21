POSTS = [
dict(slug="laptop-ram-upgrade", category="Hardware", image="img-ram",
 title="Do You Need More RAM? How to Tell Before You Buy",
 excerpt="Memory is the cheapest upgrade and the most oversold. Here is how to see whether you are actually short of it.",
 body="""Adding memory is the first advice anyone gives for a slow laptop. Sometimes it is right. Often the machine is short of something else entirely, and the money buys nothing.

## What memory does

Memory holds what is running right now: the browser, the open documents, the operating system. When it fills up, the system starts moving data to the disk, which is far slower. That is when a machine stops responding to clicks and the disk light stays on.

The symptom is specific: switching between open programs gets slow, the cursor stutters, and things that were instant take seconds. A machine that is slow from the moment it starts, or slow in one particular program, usually has a different problem.

## Measure before buying

Open the system's own resource monitor and watch the memory graph while you work normally for a few minutes, with everything you usually keep open.

- Memory near the limit with little free, and the disk active at the same time: you are short of memory.
- Memory with plenty free but the processor pegged: the processor is the limit, and memory will not help.
- Memory fine but everything slow to open: the storage is the problem, and an SSD is the upgrade.

Write the peak figure down. That number decides whether you need more.

## Can you even add it?

Check the model before ordering. Many thin laptops solder memory to the board, and a few have one slot filled and one free. The manufacturer's spec sheet or a teardown guide will say. If it is soldered, more memory means a different machine, and that changes the decision completely.

If there is a free slot, match the type and speed the machine already uses. Mixing sizes is usually fine; mixing speeds makes both run at the slower one.

## How much is enough

For browsing, documents and video calls, 8 GB is workable and 16 GB is comfortable. For photo editing, virtual machines, or dozens of browser tabs alongside a development environment, 16 GB is the floor and 32 GB is not excessive.

Buying more than you use does nothing. The system does not run faster because memory sits empty.

## When the answer is no

If the machine is four years old, has a slow spinning disk, and the memory is soldered, an SSD swap may be impossible and memory impossible too. In that case the honest answer is that the upgrade does not exist and the money belongs toward a replacement.

## The test that settles it

Watch the memory graph during your normal work. If it sits below 80 percent, more memory will not change anything you can feel. If it pins at the top and the disk churns, it will, and it is one of the cheapest improvements you can make to a laptop that is otherwise fine.""".replace("What memory does","## What memory does").replace("Measure before buying","## Measure before buying").replace("Can you even add it?","## Can you even add it?").replace("How much is enough","## How much is enough").replace("When the answer is no","## When the answer is no").replace("The test that settles it","## The test that settles it")),

dict(slug="wireless-charging", category="Hardware", image="img-wireless",
 title="Wireless Charging: Why It Is Slower and When That Is Fine",
 excerpt="It costs efficiency and heat, and it saves a port. Whether that trade is worth it depends on how you charge.",
 body="""A wireless charger is convenient in a way a cable is not: you drop the phone down and it charges. The convenience has a measurable cost, and knowing it explains why some phones get hot on a pad and why the battery ages faster.

## How the transfer works

A coil in the pad creates a changing magnetic field; a coil in the phone turns it back into electricity. The gap between the coils is wasted energy, radiated as heat. A cable loses a few percent; a wireless pad typically loses a fifth to a third, more if the phone is not centred.

That waste shows up as warmth in the phone, and heat is the thing that ages a battery.

## Slower, and why that matters

Wireless charging is usually slower than a cable, especially on cheaper pads. Slower is not automatically bad for the battery; charging overnight on a slow pad is gentler than a fast cable charge. The problem is heat, not speed.

## Where it is genuinely good

- A desk pad where the phone sits between uses: it stays topped up without you thinking about it.
- A car mount: no cable to plug in while driving.
- A bedside pad: the phone lands in one place, and the port stays free of dust and lint.
- Phones with a failing port: wireless charging keeps them usable.

## Where it is worse

- Charging while using the phone heavily, such as navigation in a hot car: the phone throttles and may stop charging entirely.
- Thick cases, magnetic plates or metal in the case: the pad cannot couple and the phone gets hot for nothing.
- Cheap pads without proper alignment: they work badly and waste more energy.
- Fast wireless charging: convenient, but the heat is real, so use it when you need the speed.

## The port argument

The most concrete benefit is mechanical: a charging port is the first thing to wear out on many phones, and lint packed into it is a common fault. Charging wirelessly most of the time keeps the port clean and unstressed, and leaves it free for data.

## Practical rules

Centre the phone on the pad, take thick cases off, keep the pad out of direct sun, and prefer a slow pad overnight. If the phone gets noticeably warm, that is energy turning into heat rather than charge; move to a cable for that session.

## The honest summary

Wireless charging is a convenience purchase, not an efficiency one. It is fine for overnight and desk use, and it is the wrong tool for a hot car or a phone you are actively using. Keep a cable for the times when speed and cool matter.""".replace("How the transfer works","## How the transfer works").replace("Slower, and why that matters","## Slower, and why that matters").replace("Where it is genuinely good","## Where it is genuinely good").replace("Where it is worse","## Where it is worse").replace("The port argument","## The port argument").replace("Practical rules","## Practical rules").replace("The honest summary","## The honest summary")),

dict(slug="windows-update-reboots", category="Software", image="img-updates",
 title="Windows Updates: Stop the Surprise Reboots Without Stopping the Patches",
 excerpt="The reboots are a scheduling problem, not a reason to turn updates off. Windows has the settings if you know where.",
 body="""The complaint is always the same: the machine restarted in the middle of work and lost it. The usual reaction is to disable updates entirely, which trades an annoyance for an unpatched machine. Windows already has the settings to fix the annoyance without that trade.

## Set active hours first

Windows will not restart during the hours you declare as active. Set them to cover your working day, including the evening if you use the machine then. This one setting removes most surprise reboots and takes a minute.

## Then set the restart window

Outside active hours, Windows picks a time to finish installing. You can tell it when that is allowed, and you can ask it to restart as soon as possible when you are ready rather than letting it choose.

The pattern that works: update when you finish for the day, restart then, and let the machine be ready in the morning.

## Pause instead of disable

Pausing updates for a week or two is a supported setting. It is the right answer before a deadline or a trip. Disabling the update service is not the same thing: it needs registry edits or third-party tools, it can break the update mechanism itself, and it leaves the machine exposed indefinitely.

## What you are actually buying by disabling

Most of what arrives in the monthly updates is security fixes for flaws that are already public by the time they ship. A machine that has not updated in a year is a known target with a published list of holes. The cost of that is much higher than a reboot at a bad moment.

## Restart is not the same as shut down

Windows' fast startup keeps part of the system state on disk, so shutting down and starting again may not apply updates the way a restart does. When you want the machine properly updated, use restart.

## Drivers are a separate question

Driver updates pushed through Windows Update are convenient but not always the best version. If a device misbehaves after an update, the manufacturer's own page usually has the correct driver. Keep the security updates automatic and treat driver updates as something you install deliberately when needed.

## The routine that stops the problem

Active hours set to your real working day, a restart window in the evening, pause when a deadline is close, and one manual check for updates a month so nothing waits too long. That is the whole of it, and it needs no third-party tool.""".replace("Set active hours first","## Set active hours first").replace("Then set the restart window","## Then set the restart window").replace("Pause instead of disable","## Pause instead of disable").replace("What you are actually buying by disabling","## What you are actually buying by disabling").replace("Restart is not the same as shut down","## Restart is not the same as shut down").replace("Drivers are a separate question","## Drivers are a separate question").replace("The routine that stops the problem","## The routine that stops the problem")),

dict(slug="ai-photo-editing-phone", category="AI", image="img-ai-photo",
 title="AI Photo Editing on a Phone: What It Does Well and What It Ruins",
 excerpt="Removing an object or extending a frame is now one tap. The results are good until they are not, and the failures are hard to spot.",
 body="""Phone photo editors now offer object removal, sky replacement, face sharpening and outpainting, all in a tap. Some of it is genuinely good. Some of it quietly damages the picture in ways you only notice months later.

## Where it works well

Removing a small distraction from a simple background: a bin, a cable, a stranger at the edge of a beach shot. The tool copies texture from around the hole, and with uniform backgrounds the result holds up.

Straightening and cropping with automatic fill at the edges. Noise reduction on a dim indoor photo, if it is applied gently.

Basic colour and exposure correction, which is old technology dressed in new words and still the most useful thing in the editor.

## Where it fails

- Faces. Sharpening and "enhancing" faces invents detail that was never recorded. At full size, people look waxy or slightly wrong, and relatives notice even if they cannot say why.
- Text and numbers. Any AI fill that crosses a sign, a plate or a document will produce characters that do not exist.
- Hands, teeth, jewellery, glasses frames: the parts models are worst at, and the parts people look at first in a family photo.
- Large removals on patterned backgrounds: tiles, brickwork, foliage. The copy-paste texture repeats visibly.
- Extending a frame (outpainting) around people: it invents extra background that may contradict the real scene.

## The rule that saves you

Keep the original. Every one of these tools produces a new file; the original is the only record of what was actually there. If the edit is for a family photo or anything that might be printed, keep both and edit a copy.

## Check at full size, not on the phone

A phone screen hides the artefacts. Look at the edited area at 100 percent on a larger screen before you share or print. The invented detail is obvious there and invisible on a 6-inch display.

## When to skip the AI entirely

For documents, receipts, ID photos, property photos, insurance claims or anything that may be examined later, do not use generative fill at all. Those images are evidence of a state, and changing them is a different category of act from brightening a holiday snap.

## A sensible setting

Leave the automatic "enhance" off by default and apply edits deliberately. The automatic pass is what produces the waxy faces, and it is applied to photos where nobody asked for it.

## The honest summary

AI editing is excellent at removing small distractions and poor at anything involving people's faces or text. Use it for the small stuff, keep the original, and look at the result at full size before you trust it.""".replace("Where it works well","## Where it works well").replace("Where it fails","## Where it fails").replace("The rule that saves you","## The rule that saves you").replace("Check at full size, not on the phone","## Check at full size, not on the phone").replace("When to skip the AI entirely","## When to skip the AI entirely").replace("A sensible setting","## A sensible setting").replace("The honest summary","## The honest summary")),

dict(slug="lost-phone-recovery", category="Security", image="img-lost-phone",
 title="Lost Your Phone? The Order That Actually Gets Your Accounts Back",
 excerpt="Losing the phone is the small problem. Losing the number and the second factor is the one that locks you out for weeks.",
 body="""A lost phone takes with it three things at once: the device, the phone number, and usually the second factor for every account. The order you do things in decides whether you are back in an hour or arguing with support for a week.

## First, ten minutes: find or freeze it

Use the platform's device finder from any browser: Apple's Find My or Google's Find My Device. Both will show the last location, play a sound, lock the screen with a message, and erase the device. Lock it first; erase only when you have decided the phone is not coming back, because erasing removes the ability to locate it.

If the phone held a payment card, freeze the card from the bank's app now, not later.

## Second: protect the number

Call the carrier and ask for a SIM block or a replacement SIM with the same number. This is urgent because the number is the recovery route for most accounts, and a stolen phone with an unlocked SIM is a two-factor bypass for whoever holds it.

Ask them explicitly to require your account PIN for any future SIM change.

## Third: change passwords, email first

Start with the email account, because every other reset flows through it. Change the password from a device you control, then sign out all other sessions, then check the recovery address and phone number are still yours.

Then do the same for banking, and for anything holding payment details.

## Fourth: the second factor

This is where a lost phone hurts most. If you use an authenticator app that was only on that phone, you need the recovery codes you saved when you set it up. If you did not save them, the provider's account recovery is the route, and it can take days.

This is the moment to write down what you will do differently: recovery codes stored somewhere that is not the phone, and a second factor that is not only on the phone.

## Fifth: the accounts that trusted the device

Sessions on the lost phone stay valid until you end them. Go through the important services - email, cloud storage, social, shopping - and sign out of all devices. Most have a "your devices" page that lists what is signed in.

## What not to do

Do not reply to messages claiming to have found the phone and asking for a password to "verify" it. Do not post the phone number publicly asking for help. Do not reuse the old password anywhere.

## Afterwards

Replace the SIM, restore from backup to the new phone, and set up the second factor again - this time with the recovery codes saved offline. The whole sequence is unpleasant but short, if the order is right.""".replace("First, ten minutes: find or freeze it","## First, ten minutes: find or freeze it").replace("Second: protect the number","## Second: protect the number").replace("Third: change passwords, email first","## Third: change passwords, email first").replace("Fourth: the second factor","## Fourth: the second factor").replace("Fifth: the accounts that trusted the device","## Fifth: the accounts that trusted the device").replace("What not to do","## What not to do").replace("Afterwards","## Afterwards")),

dict(slug="tv-spec-sheet", category="Buying", image="img-tv-specs",
 title="Buying a TV: What the Spec Sheet Hides",
 excerpt="Every box claims a big number. The numbers that decide whether you like the picture are the ones usually left off.",
 body="""Television marketing has settled on a few impressive figures. They are not the ones that decide whether a film looks right in your living room.

## Resolution is not picture quality

A 4K panel shows more detail, but at normal viewing distance on a 55-inch screen most people cannot tell 4K from good 1080p. What they can tell instantly is contrast and colour. A cheap 4K set next to a good 1080p set looks worse, not better.

## Contrast decides how films look

Look for the panel type. VA panels have deep blacks and good contrast but narrow viewing angles. IPS panels keep colour across angles but look grey in dark scenes. OLED gives per-pixel light and near-perfect blacks, at a higher price and with a risk of permanent marks from static logos.

If you watch films in a dark room, contrast matters more than brightness. If your sofa is at an angle to the screen, viewing angles matter more than contrast.

## Brightness and HDR claims

"HDR" on a budget set usually means the television accepts an HDR signal, not that it can display one. Real HDR needs high brightness and good local dimming. Without those, HDR content often looks dimmer and worse than the same content in standard mode.

For a bright room, look for a brightness figure in nits and read a review that measured it. Manufacturer figures are measured in conditions you will never reproduce.

## Refresh rate and motion

A 120 Hz panel handles fast motion better than 60 Hz, and that matters for sport and games. Be careful with "motion rate" numbers, which are invented multiples of the real refresh rate. The honest figure is the panel's refresh rate in hertz.

## The ports decide what you can connect

Check the version of each HDMI port: on many sets only one port supports the full feature set, and the others are limited. If you plan to connect a console, a soundbar and a streaming stick, count the ports and check which ones carry what you need.

## Sound

Flat televisions sound flat. Assume you will add a soundbar or speakers, and budget for it. A set with excellent picture and unusable sound is a set that needs another purchase.

## The size question

Bigger is almost always better until it dominates the room. The old rule of sitting distance was written for standard definition. For 4K, sitting closer than that rule suggests is fine.

## What to spend on

Spend on the panel and the ports, not on the smart software. The built-in apps will be abandoned years before the panel wears out, and a cheap streaming stick fixes that. A good panel with an old interface beats a bad panel with a new one.""".replace("Resolution is not picture quality","## Resolution is not picture quality").replace("Contrast decides how films look","## Contrast decides how films look").replace("Brightness and HDR claims","## Brightness and HDR claims").replace("Refresh rate and motion","## Refresh rate and motion").replace("The ports decide what you can connect","## The ports decide what you can connect").replace("Sound","## Sound").replace("The size question","## The size question").replace("What to spend on","## What to spend on")),

dict(slug="usb-c-hubs-docks", category="Hardware", image="img-usb-hub",
 title="USB-C Hubs and Docks: Which Ports You Actually Get",
 excerpt="Two hubs with the same ports on the box can behave completely differently. The difference is what the laptop's port can carry.",
 body="""A hub is a splitter for a port that was never designed to be split without limits. Two products with identical port lists can behave very differently, and the reason is in the laptop, not the hub.

## The laptop's port has a budget

A USB-C port carries data, video, and power over one connector, but not unlimited amounts of each at once. A port that supports video and charging and fast data can do all three, within its own limits. A port that only does data will never output video, whatever the hub claims.

Check the laptop's specification for which of its USB-C ports support display output and power delivery. On many laptops only one does, and it is usually the one you are already using for charging.

## What the ports really are

- USB-A ports on a cheap hub usually share one slower connection. Copying between two of them at once is slower than either alone.
- HDMI on a hub is limited by the video capability of the laptop's port, not by the hub. 4K at 60 Hz needs a port that supports it.
- Ethernet on a small hub is often a slow adapter. Fine for browsing, poor for large transfers.
- Card readers are usually slow unless the hub is a powered dock.

## Power delivery is the hidden limit

A hub that passes through 100 W may only deliver 85 W to the laptop, and the laptop may need more than that under load. The result is a battery that drains slowly while plugged in. If the laptop came with a 100 W supply, look for a dock that passes through more than that, or one with its own power supply.

## Powered versus unpowered

An unpowered hub runs off the laptop's port. Connect an external drive, a card reader and a phone and it may drop devices or disconnect. A powered dock has its own supply and behaves like a small expansion chassis. If you are connecting drives, buy powered.

## Heat and cables

Hubs get warm; that is normal. But a hub that gets hot and drops the display is being asked to do more than the port allows. The cable matters too: a charge-only cable will not carry video or fast data, and the cable supplied with a cheap hub is often the weak link.

## What to check before buying

Which ports on your laptop support video, how much power the laptop draws, what resolution and refresh rate you need, and whether you need to charge through the hub at the same time. Then match the hub to those four answers rather than to the length of its port list.

## The short version

Buy a powered dock for drives and displays, an unpowered hub for travel and mice, and check the laptop's port capabilities first. A hub cannot add a capability the port does not have.""".replace("The laptop's port has a budget","## The laptop's port has a budget").replace("What the ports really are","## What the ports really are").replace("Power delivery is the hidden limit","## Power delivery is the hidden limit").replace("Powered versus unpowered","## Powered versus unpowered").replace("Heat and cables","## Heat and cables").replace("What to check before buying","## What to check before buying").replace("The short version","## The short version")),

dict(slug="sms-scams", category="Security", image="img-sms-scam",
 title="SMS Scams: The Delivery Message That Is Not Yours",
 excerpt="A parcel you are not expecting, a toll you did not use, a bank that texts from a normal number. The pattern is the same.",
 body="""Text message scams have one thing in common: they arrive as something ordinary and ask you to act quickly. The wording changes constantly; the shape does not.

## The common shapes

- A delivery that could not be completed, with a small fee to reschedule.
- An unpaid toll or parking charge.
- A bank alert about a transaction you did not make, with a link to "review" it.
- A message that appears to come from your own number, or from a family member with a new number asking for money.
- A job offer or a refund, both asking for bank details.

## Why they work

The link goes to a page that copies a real brand closely enough to fool a glance. It asks for a card number, a login, or a one-time code. Sometimes it asks you to install an app, which is the more dangerous version: the app can read the codes that arrive afterwards.

## The rule that beats all of them

Do not use the link. Open the organisation's own app or type its address yourself. If the message is real, the same information will be waiting there. If it is not real, the link was the entire attack.

## Never read a code out

No bank, delivery company or government office will ask you to read back a code that arrived by text. A code is the last line of defence, and anyone asking for it is on the other side of it.

## Spotting the fake sender

A message can appear under a real company's name; the sender label is not verified on most networks. Look instead at the link's actual domain, which is often a random string or a misspelling. On a phone, press and hold the link to preview the address before tapping.

## If you already tapped

Disconnect nothing in panic, but act in order: change the password on the account involved, from a different device; check for new payees or orders; call the bank using the number on the card, not the one in the message; and if you installed an app, remove it and check for device administrator permissions it may have taken.

## Reducing the volume

Register the number with your carrier's spam reporting if it exists, block and report each message, and turn on the spam filter your phone's messaging app provides. Do not reply, not even to say stop: a reply confirms a live number.

## The habit worth building

Treat every unexpected message with a link as hostile until you have checked it independently. The cost is thirty seconds of opening an app; the alternative is a drained account or a phone full of someone else's software.""".replace("The common shapes","## The common shapes").replace("Why they work","## Why they work").replace("The rule that beats all of them","## The rule that beats all of them").replace("Never read a code out","## Never read a code out").replace("Spotting the fake sender","## Spotting the fake sender").replace("If you already tapped","## If you already tapped").replace("Reducing the volume","## Reducing the volume").replace("The habit worth building","## The habit worth building")),

dict(slug="printer-ink-subscriptions", category="Buying", image="img-printer-ink",
 title="Printer Ink Subscriptions: The Lock-In Nobody Reads",
 excerpt="Cheap hardware, ink by the month, and a printer that stops working when you cancel. The terms are worth reading before the first page.",
 body="""Printers are sold the way mobile phones once were: the hardware is cheap because the ink is where the money is. Subscriptions made that model more explicit, and the terms are stricter than most buyers expect.

## How the subscription works

You pay per month for a page allowance. The printer is often discounted or included. Ink arrives automatically when the printer reports it is low. Pages over the allowance are charged, and unused pages may or may not roll over.

The catch is in what happens when you stop paying. On several programmes the printer refuses to print at all while the subscription is inactive, and the cartridges that came with it stop working. That is not a malfunction; it is the design.

## Read these four things

- What happens on cancellation. Does the printer work with ordinary cartridges afterwards?
- Whether the cartridges are region-locked or tied to the account.
- The page allowance and how pages are counted - a photo or a double-sided sheet may count as more than one.
- The minimum term and the price after any introductory period.

## The arithmetic

Estimate your real monthly page count, honestly. Most households print far less than they think. If you print twenty pages a month, a subscription sized for a hundred is a bad deal, and a cheap laser printer with a toner cartridge that lasts a year may cost less over three years.

If you print a lot of colour photos, the subscription can genuinely be cheaper than buying ink at retail.

## Where it makes sense

Heavy, predictable printing, especially colour, where the allowance matches actual use and the printer discount is real. Businesses with several printers and a known volume.

## Where it does not

Occasional printing. Anything where you might cancel. Anyone who wants to use third-party ink or refill cartridges - check the terms, because many programmes forbid it and the printer may refuse them.

## The alternative that keeps working

A plain laser printer for documents, bought outright, with a toner cartridge that lasts hundreds of pages. Slower for photos, but it does not stop working because a payment failed, and it sits idle for months without clogging.

## Before you sign

Work out the three-year cost of the subscription including the ink and the hardware, and compare it with a printer bought outright and fed with the ink you choose. Then read the cancellation clause. If the clause makes the printer useless without the subscription, you are not buying a printer; you are renting one.""".replace("How the subscription works","## How the subscription works").replace("Read these four things","## Read these four things").replace("The arithmetic","## The arithmetic").replace("Where it makes sense","## Where it makes sense").replace("Where it does not","## Where it does not").replace("The alternative that keeps working","## The alternative that keeps working").replace("Before you sign","## Before you sign")),

dict(slug="voice-cloning-scams", category="Security", image="img-voice-scam",
 title="Voice Cloning Scams: The Call That Sounds Like Family",
 excerpt="A few seconds of audio is enough to copy a voice. The defence is a question only the real person could answer.",
 body="""A voice that sounds like your son, your mother or your boss, asking for money urgently. The technology to fake that voice is cheap and the audio it needs is public: a video, a voice note, a story on social media.

## How the copy is made

A short sample is enough. Cloning tools take seconds of clean speech and produce a voice that reads any script. The result is not perfect under analysis, but on a compressed phone call, with background noise and a stressed listener, it is convincing.

Scammers combine it with what they can find publicly: names, relationships, travel plans, a recent job. The call feels informed, which is what makes it believable.

## The pressure is the tell

Every version of this scam creates urgency: an accident, an arrest, a failed payment, a kidnapping, a deal closing. Urgency exists to stop you from checking. That is the moment to slow down, and it is the only reliable defence.

## Ask something a copier cannot know

A question whose answer is not on the internet: the name of a pet that died years ago, what you ate at a specific dinner, an old address, a private nickname. If the caller deflects, gets angry, or says the line is bad, that is the answer.

Better still, hang up and call the person back on the number you already have for them. Do not use a number the caller gives you.

## What never to do on an urgent call

- Send money by transfer, especially to an account you have not used before.
- Buy gift cards or vouchers and read out the codes. No legitimate request does this.
- Share a code that arrived by text.
- Stay on the line while you "verify" anything.

## If you already sent money

Call the bank immediately and ask them to recall the transfer; the first hours matter. Report it to the police with the number and any recording. Change any password or code you shared.

## Protecting the people around you

Agree a family code word, offline, that is used when money is requested by phone. Tell older relatives that a familiar voice is no longer proof of identity. Keep the conversation boring and specific: who would call whom, and how money would actually be requested in an emergency.

## The honest summary

Voice is no longer an identity check. Identity is a number you called yourself, a question only the person could answer, and a rule that money never moves on an urgent call without a second channel.""".replace("How the copy is made","## How the copy is made").replace("The pressure is the tell","## The pressure is the tell").replace("Ask something a copier cannot know","## Ask something a copier cannot know").replace("What never to do on an urgent call","## What never to do on an urgent call").replace("If you already sent money","## If you already sent money").replace("Protecting the people around you","## Protecting the people around you").replace("The honest summary","## The honest summary")),
]
