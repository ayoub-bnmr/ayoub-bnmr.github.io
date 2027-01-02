import json, os

NEW = [
dict(slug="tv-remote-not-working", category="Gadgets", query="tv remote not working",
 title="TV Remote Not Working: Pair It, Clean It, Reset It, in That Order",
 excerpt="Most dead remotes are a pairing that dropped, a blocked infrared window or flat batteries. Test each in two minutes before buying a new one.",
 body="""A television remote that stops working is usually not broken. It has lost its pairing, its batteries are low, or something is covering the window that sends the signal. Work through the checks below in order and most remotes come back.

## Check the batteries properly

Batteries that still power a clock can be too weak for an infrared remote. Swap in a pair you know are fresh, not ones from a drawer. Look at the contacts inside the compartment: a little white crust on a contact is enough to break the circuit. Wipe it with a dry cloth and bend the spring contact slightly so it presses on the battery.

## Use your phone camera to see the signal

An infrared remote is invisible to the eye, but most phone cameras show it. Point the remote at the camera lens, press a button, and watch the phone screen. A purple or white flash means the remote is transmitting.

- **Flash, but the TV ignores it:** the remote works and the TV is the problem.
- **No flash:** the remote is dead, blocked or needs pairing.

## Clean the window and the buttons

Dust and sticky residue on the front window weaken the signal. Wipe it. On a remote with rubber contacts, buttons that need a hard press are a sign the carbon pads are dirty: open the remote, wipe the pad and the circuit board with a dry cloth or a little isopropyl alcohol, and close it.

## Pair it again

Bluetooth remotes, which most smart TVs now ship with, pair rather than beam. Point the remote at the TV and hold the pairing combination: on most Samsung sets it is the back and play/pause buttons for three seconds, on LG it is the wheel press, on Sony it is the home and volume-down combination. The TV shows a pairing message when it works.

If the remote never pairs, the television may have forgotten it after a firmware update. Check the TV's own menu for a remote or accessory list and remove the old entry first.

## Test the TV with its own buttons

Every TV has a control under the logo or on the back edge. If those buttons work, the set is fine and the fault is the remote or its receiver. If they do not, the TV's receiver board or the set's software is the problem.

## When the phone app is the answer

The manufacturer's app turns a phone into a remote over Wi-Fi, and it works when the infrared or Bluetooth path does not. It is a fair stopgap while you wait for a replacement. It is not a fix: the app needs the TV on the network, so it cannot help you set up the network in the first place.

## Buying a replacement

Match the model number printed inside the battery compartment, not the TV brand alone. Universal remotes work for the basic buttons and usually fail on the smart features.""",
 sections=["gadgets", "howto"]),

dict(slug="phone-not-ringing", category="Phones", query="phone not ringing incoming calls",
 title="Phone Not Ringing on Incoming Calls: What to Check, in Order",
 excerpt="Calls that go straight to voicemail, or arrive silently, are usually a Do Not Disturb setting, a blocked number or a carrier feature, not a broken speaker.",
 body="""A phone that does not ring is one of the most common complaints, and the cause is almost never hardware. The order below goes from settings you changed by accident to the ones your carrier controls.

## Start with the silent switch and Do Not Disturb

On iPhone, the switch above the volume buttons silences the ringer while calls still arrive. Check it first, then look at the moon icon in Control Centre.

Do Not Disturb and its newer forms, Focus and Bedtime, silence calls on a schedule. If calls ring during the day and not at night, that is the schedule working as set, not a fault. Look at Settings, Focus, and check which contacts are allowed through.

On Android, check the sound profile and the Do Not Disturb schedule in Settings, Sound. Some phones also have a "silence unknown callers" switch, which sends every number not in your contacts straight to voicemail.

## Volume for calls is separate from media volume

Media volume and ring volume are two different sliders. Play a video to check the media level, then press a volume key on the home screen without any media playing: that slider is the ringer. On many Android phones the ringer can be at zero while everything else is loud.

## Blocked numbers and call screening

Check the blocked list in the phone app. A number you blocked months ago still tries, and you never see it. On Android, the phone app also has a spam filter that silently rejects calls it scores as junk, and legitimate callers do get caught by it.

## Carrier features that stop the ring

Voicemail and call forwarding live on the network, not on the phone. If a forwarding rule was set by accident, or a "do not disturb" service is active on the line, calls go elsewhere and the phone never rings.

Dial the carrier's service code or open its app and look for forwarding and call-barring. On many networks, forwarding to voicemail is set by default and something has overwritten it.

## Test with a second phone

Call your number from another phone and listen. If the caller hears it ring and your phone stays silent, the network is delivering and your phone is suppressing. If the caller hears one ring and then voicemail, the call is being diverted before it reaches you.

## The last two checks

Restart the phone: a stuck telephony process stops ringing while everything else works. Then check whether the ringtone file itself is missing or set to none, which happens after some restores.

If the phone rings on speaker but not on the earpiece, that is a different problem: the earpiece speaker, not the ringer.""",
 sections=["phones", "howto"]),

dict(slug="email-attachment-too-large", category="Internet", query="email file too large",
 title="Email Attachment Too Large: How to Send Big Files Without Paying",
 excerpt="Mail servers cap attachments far below what people expect. These routes get a large file to someone today, free, without a paid plan.",
 body="""The attachment limit is set by the recipient's mail server as much as yours. Gmail allows 25 MB, Outlook 20 MB for most accounts, and corporate servers often cap at 10 MB. A file over the limit either fails to send or bounces back hours later.

## Check the real size first

Photos and videos look small in a folder and are large in bytes. A one-minute phone video can pass 100 MB. Look at the file size before you try again: if it is over about 20 MB, assume it will fail somewhere.

Compress what can be compressed. A PDF can be reduced by exporting it again at a lower image quality. A folder of photos can be zipped, though photos and videos barely shrink because they are already compressed.

## Send a link, not the file

The reliable free route is to upload the file and send a link.

- **Google Drive:** upload, right click, Share, and set "Anyone with the link" if the recipient has no Google account. Drive handles files far larger than mail.
- **OneDrive and Dropbox:** the same idea, with their own free storage limits.
- **WeTransfer:** free for files up to 2 GB, no account needed, link expires after a few days.
- **WhatsApp or Telegram:** fine for photos and short video, and both recompress, which matters if quality counts.

Set an expiry or remove the file afterwards if it contains anything private. A public link stays public until you change it.

## When the recipient cannot use links

Some offices block cloud storage. In that case split the file: most archive tools can create a multi-part archive, and each part goes in a separate email. It is clumsy, but it works inside a 10 MB cap. Tell the recipient how many parts to expect, because a missing part makes the archive useless.

## The mistake to avoid

Do not rename a large file to a different extension, and do not send it in several copies of the same message hoping one gets through. Both waste time and the second one can get your address flagged as a spam source.

## What not to pay for

Almost every paid "send big files" service duplicates something free: Drive, OneDrive, WeTransfer. Unless you need tracking, a custom domain or an audit trail for a business, the free route covers it.""",
 sections=["internet", "howto"]),

dict(slug="usb-port-not-working", category="Computers", query="usb port not working windows 11",
 title="USB Port Not Working in Windows 11: Port, Cable or Driver",
 excerpt="One dead port is usually hardware. Every port failing is almost always Windows. This order tells you which before you open the laptop.",
 body="""A USB port that stops working is either a physical fault, a power problem or a driver problem, and the pattern of what fails points to which.

## Read the pattern

- **One port dead, others fine:** the port itself, or the device you plug into it.
- **All ports dead:** a Windows driver or power state, not the ports.
- **Works in one orientation only:** a USB-C port with a damaged set of pins.
- **Device appears then disappears:** power delivery, or a failing cable.

## Test the device somewhere else

Plug the same device into another computer. If it fails there too, the device or its cable is the problem and the port is fine. This one test saves the most time.

Then try another cable. Cables fail more often than ports, especially charge-only cables that carry no data at all. A cable that charges a phone proves nothing about data.

## The Windows side

Open Device Manager with the keyboard: Windows key, type device manager, Enter. Look for Universal Serial Bus controllers.

- An entry with a warning triangle: right click, Uninstall device, then restart. Windows reinstalls it on boot.
- Nothing at all when you plug something in: the port is not seeing the device. Try the port with a different device to confirm.

Then turn off USB selective suspend, which lets Windows cut power to a port and sometimes fails to wake it: Power Options, Change plan settings, Change advanced power settings, USB settings. Set it to Disabled and retry.

## Power and hubs

A desktop's front ports and a laptop's unpowered hub cannot always supply enough current for an external drive. Use a rear port on a desktop, and a powered hub for drives. A drive that clicks and disappears is asking for more power.

## Physical checks

Look inside the port with a light. Lint packed into a phone or laptop port is common, and a wooden toothpick removes it. Do not use metal. If the port feels loose, the connector is damaged and no driver will fix it.

## When it is the board

If one port is dead after a knock, or a USB-C port works in one orientation, the connector or its solder joints need a repair. On a laptop that is a bench job. On a desktop, a PCIe USB card is cheaper than a board repair and adds ports at the same time.""",
 sections=["computers", "howto"]),

dict(slug="bluetooth-not-working-windows-11", category="Computers", query="bluetooth not working windows 11",
 title="Bluetooth Not Working in Windows 11: The Fixes That Actually Help",
 excerpt="A missing Bluetooth toggle, a device that will not pair, or audio that drops: each has a different cause and a different fix.",
 body="""Windows 11 loses Bluetooth in three distinct ways, and the fix depends on which one you have.

## The toggle is gone

If the Bluetooth switch is missing from Settings, Windows does not see an adapter.

1. Check the hardware switch or the Fn key combination. Many laptops have a function key that disables the radio, and it survives reboots.
2. Open Device Manager and look for Bluetooth. If it is absent, expand View, Show hidden devices and look again.
3. Check whether the adapter is disabled in the BIOS or UEFI. Some laptops ship with the radio off there.

A desktop with no Bluetooth at all needs a USB dongle. That is normal, not a fault.

## The toggle exists but nothing pairs

Put the device in pairing mode and keep it within a metre of the computer. Then remove the old entry before adding it again: Settings, Bluetooth and devices, find the device, Remove device, and pair fresh. A stale pairing blocks a new one and the error message rarely says so.

If pairing still fails, run the Bluetooth troubleshooter once: Settings, System, Troubleshoot, Other troubleshooters. It fixes driver state more often than people expect.

## Audio drops or stutters

Bluetooth audio shares the 2.4 GHz band with Wi-Fi and with USB 3 ports. A dongle plugged next to a USB 3 port or a hub can stutter continuously. Move the dongle to another side of the laptop, or use an extension cable.

Also check which audio device Windows picked. Right click the speaker icon, Sound settings, and confirm the output is the headphones and not the laptop speakers.

## Reinstall the driver properly

In Device Manager, right click the Bluetooth adapter, Uninstall device, tick "Attempt to remove the driver" if offered, then restart. Windows installs a generic driver on boot. If the laptop maker ships a Bluetooth driver for your model, install that afterwards: the generic one works but drops connections more often on some chips.

## When the radio is failing

A Bluetooth adapter that disappears from Device Manager after a while, or works only when the laptop is cool, is failing. On a laptop the module is usually a small card you can replace. On a desktop, a new USB adapter costs less than the repair.""",
 sections=["computers", "howto"]),

dict(slug="phone-camera-not-focusing", category="Phones", query="phone camera not focusing",
 title="Phone Camera Not Focusing: Fixes Before You Pay for a Repair",
 excerpt="Blurry photos from a phone camera are usually a smeared lens, a case in the way or a stuck autofocus. These checks find which.",
 body="""A phone camera that will not focus is frustrating because the hardware is often fine. Work through the cheap causes first.

## Clean the lens properly

Fingerprints are the most common cause of soft photos, and a shirt does not remove the oil. Wipe the lens with a microfibre cloth and a little breath. Look at the glass at an angle: a scratch across the lens shows as a bright line under a light.

Take the case off. Cases with a thick lip around the camera opening catch light and stop the lens from moving freely on some phones.

## Check what is in front of the lens

Screen protectors for the camera, cheap lens covers and stickers all degrade focus. So does a plastic film left on from new, which people miss for months.

## Test the other cameras

Most phones have several lenses. Open the camera and switch between the wide, ultra-wide and telephoto views.

- **One lens blurs, others are sharp:** that module is the problem.
- **All lenses blur:** software, or something on the glass covering all of them.

## Software checks

Restart the camera app, then the phone. Clear the camera app's cache on Android. Check for a system update: autofocus fixes ship in point updates.

Tap to focus on a near object and then a far one. If the image hunts back and forth and never settles, autofocus is struggling. If it settles on nothing at all, the focus motor may be stuck.

Some phones refuse to focus when the battery is very low, because the camera limits power. Charge it and try again.

## Vibration and drops

Optical image stabilisation and autofocus are moving parts. A phone that has been dropped, or used for years on a motorbike, can lose focus permanently while everything else works. That is a camera module replacement, not a software fix.

A phone that buzzes when you shake it gently has a loose module and needs a repair.

## Before you pay

Compare one photo taken by a friend's phone in the same light. If the difference is only in low light, it may be the sensor's limit rather than a fault. Then check the price of a camera module replacement against the price of the phone: on older phones the repair often costs more than the device is worth.""",
 sections=["phones", "howto"]),

dict(slug="smart-tv-not-connecting-to-wifi", category="Networking", query="smart tv not connecting to wifi",
 title="Smart TV Not Connecting to Wi-Fi: The Order That Fixes It",
 excerpt="Televisions are the fussiest device on most home networks. These steps cover the band, the password, the router and the TV's own memory.",
 body="""A television that will not join the Wi-Fi is usually failing on one of four things: the band, the password, the router's settings, or a saved network the TV refuses to forget.

## Get the basics right

Turn the TV off at the wall for a minute, not just into standby. Televisions keep network state in memory and a full power cycle clears it.

Then re-enter the password rather than relying on the saved one. Type it slowly: TV remotes make typos easy, and the password field hides what you typed. Watch for capital letters and for a space at the end.

## The band problem

Many smart TVs support only 2.4 GHz. If the router publishes one network name for both bands, the TV may keep trying the 5 GHz side and fail. Split the bands in the router settings, giving 2.4 GHz and 5 GHz different names, and connect the TV to the 2.4 GHz one.

This single change fixes a large share of "TV will not connect" cases.

## Router settings that block a TV

- **MAC filtering:** if it is on, the TV needs to be added.
- **Guest network:** isolation blocks the TV from your phone, which breaks casting even when the TV is online.
- **WPA3 only:** older TVs do not support it. Use WPA2 mixed mode.
- **DHCP pool exhausted:** a small address range fills up with phones and laptops. Widen it.
- **Parental controls or a schedule:** some routers cut a device off by schedule without telling the TV.

## Forget the network and start again

On the TV, open the network settings, remove the saved network, and search again. A saved entry with an old password blocks every new attempt, and the TV's error message is usually just "cannot connect".

## When the TV connects but nothing loads

A TV that joins the network but shows no apps has a DNS or date problem. Set the TV's date and time to automatic, and try a different DNS such as 1.1.1.1 in the TV's network settings.

## The fallback that always works

A network cable, if the TV has a port, or a powerline adapter. Both are more reliable than Wi-Fi for a television that streams every evening, and neither needs any settings.""",
 sections=["internet", "howto"]),

dict(slug="printer-printing-blank-pages", category="Hardware", query="printer printing blank pages",
 title="Printer Printing Blank Pages: Ink, Head or File?",
 excerpt="A printer that feeds paper and prints nothing is usually a clogged head or an empty cartridge the printer still reports as full.",
 body="""Blank pages coming out of a working printer point at one of three things: no ink reaching the paper, a print head that is not firing, or a document that is genuinely blank in the places you expected ink.

## Confirm the printer thinks it has ink

Open the printer's own status page, from its screen or its web interface. Cartridges that have not been used for weeks can dry out, and some printers report them as full because the chip counts pages, not ink.

If you refill cartridges yourself, a refilled one that prints nothing usually needs the chip reset or the vent tape removed. Check that the protective tape is off a new cartridge: it is the single most common cause of a first blank page.

## Run the head check

Every printer has a nozzle check or test page in its own menu. That test does not go through the computer, so it separates the printer from the document.

- **Test page blank too:** the printer is the problem.
- **Test page prints:** the printer is fine and the job is the problem.

On an inkjet that has sat unused, a head clean cycle usually brings it back. Run one, print the check page, and repeat up to three times. More than that wastes ink and can flood the waste pad.

## The document side

White text on a white background, a very light grey font, or a page printed from a PDF with a white overlay all produce blank sheets. Open the same file and print to PDF first: if the PDF preview is blank, the file is the problem, not the printer.

Check the paper size setting as well. A document laid out for A4 printed on a 4x6 photo paper setting prints almost nothing.

## Laser printers

A laser printer that prints blank pages is usually out of toner, or the toner cartridge is not seated. Take it out, rock it gently side to side, and put it back. If the drum unit is separate, check its life counter: a worn drum prints faint pages that can look blank at a glance.

## When it is a repair

A print head that stays dead after three cleaning cycles, or a laser that prints blank with a new cartridge, is a hardware fault. On cheap inkjets the head often costs more than a new printer. Compare before you authorise a repair.""",
 sections=["computers", "howto"]),

dict(slug="windows-update-stuck", category="Software", query="windows update stuck",
 title="Windows Update Stuck: What to Do at 0%, 99% and Everywhere Between",
 excerpt="A stalled update is usually a stuck service or a full disk, not a broken Windows. Here is the order that clears it without a reinstall.",
 body="""Windows Update can sit at the same percentage for hours. Where it is stuck tells you what to try, but the first steps are the same.

## Give it time, then look at the disk

A large feature update genuinely takes 30 to 60 minutes on a slow disk. Before you intervene, check free space: Windows needs 20 GB or more for a feature update. Settings, System, Storage shows what is using space, and Windows also keeps an old installation that can be removed after a successful update.

If the drive is nearly full, the update will fail or hang at a high percentage.

## The stuck at 0% case

This is almost always the update service or the network, not the update itself.

1. Restart the computer. Not shutdown: with fast startup on, shutdown is a kind of hibernation and does not reset the services.
2. Disconnect any VPN. Updates download over the VPN tunnel and stall.
3. Run the built-in troubleshooter: Settings, System, Troubleshoot, Other troubleshooters, Windows Update.

If it stays at 0%, reset the update components from an administrator Command Prompt: stop the Windows Update and Background Intelligent Transfer services, rename the SoftwareDistribution folder, then start the services again. Windows recreates the folder on the next check. This clears a corrupted download cache and is the single most effective fix.

## Stuck at 99% or at "Restarting"

The download is finished and Windows is applying it. At 99% it is usually finishing driver installation, and it can genuinely take 20 minutes on a mechanical drive. Leave it.

If it stays over an hour, restart the machine. Windows rolls the update back rather than breaking. You may then need to free space or disconnect a peripheral that is blocking driver installation: printers and external drives are the usual culprits.

## When the update keeps failing

Note the error code and search it with the exact build number. Error 0x80070070 is space, 0x800f0922 is often the system reserved partition, 0x8024402c is a proxy or network block.

For a machine that fails repeatedly, the Windows Update Assistant from Microsoft's site bypasses the normal pipeline and installs the same build. It is the fastest way out when the built-in updater is corrupted.

## What not to do

Do not delete the Windows folder, do not disable Windows Update permanently, and do not use registry cleaners. Each of those creates a bigger problem than the update did.""",
 sections=["computers", "howto"]),

dict(slug="mobile-hotspot-not-working", category="Networking", query="mobile hotspot not working",
 title="Mobile Hotspot Not Working: Fixes for the Phone, the Laptop and the Carrier",
 excerpt="A hotspot that will not appear, will not connect, or connects with no internet has three different causes. Find which one you have.",
 body="""Tethering fails in three ways, and each has its own cause: the network does not appear, it appears but will not connect, or it connects and there is no internet.

## The hotspot does not appear

The phone's hotspot has to be switched on, and some phones switch it off after a few minutes with no devices connected. Check the hotspot screen and the timeout setting.

Also check the band. Many Android phones broadcast on 2.4 GHz by default and can be switched to 5 GHz, which older laptops cannot see. If your laptop cannot find the network, set the hotspot to 2.4 GHz.

## It appears but will not connect

A wrong password is the usual answer, and phone keyboards make it easy to get wrong. Set a simple password temporarily to test, then change it back.

If the phone allows only one device and another is already connected, the new one is refused without a clear message. Check the connected devices list.

On iPhone, the Personal Hotspot may only be visible to devices signed into the same Apple account. Turn on "Maximise Compatibility" if an older laptop cannot see it.

## It connects but there is no internet

This is a carrier or plan issue more often than a phone issue.

- **The plan does not include tethering.** Many mobile plans block hotspot data even when the phone has data. The phone shows a connection and nothing loads.
- **Data saver or a limit reached.** Check the phone's data usage for the hotspot specifically.
- **APN settings for tethering.** Some carriers need a separate APN for hotspot traffic.

Test by loading a page on the phone itself with Wi-Fi off. If the phone has internet and the laptop does not, the block is between the phone and the carrier.

## Laptop-side checks

Forget the network and reconnect. Set the laptop's IP to automatic. Turn off any VPN on the laptop: a VPN that connects before the hotspot does will keep the machine pointing at a dead tunnel.

If the laptop sees the network but gets no address, the phone's DHCP is failing. Restarting the hotspot usually clears it.

## When USB tethering is better

A cable is faster, more stable and charges the phone at the same time. On Android it is in the same hotspot menu; on iPhone it needs the hotspot on and the trust prompt accepted. For a long working session it beats Wi-Fi every time.""",
 sections=["internet", "howto"]),
]

path = os.environ.get("POSTS_PATH", "data/posts.json")
posts = json.load(open(path, encoding="utf-8"))
have = {p["slug"] for p in posts}
added = [p for p in NEW if p["slug"] not in have]
posts.extend(added)
json.dump(posts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("added", len(added), "total", len(posts))
