from facts import *
A = f'<a href="{APP}">Kompresso</a>'
S = {n: (h, mb) for n, h, mb in SOURCES}
def a(name, target): h, mb = S[name]; return after(mb, h, target)

import re
NB = lambda c: str(c).replace(" ", "\u00a0") if re.fullmatch(r"[\d.,]+ (MB|GB|min|s)( [\d]+ s)?", str(c)) else c
def table(head, rows, caption=""):
    return ('<div class="table-wrap"><table>' + (f"<caption>{caption}</caption>" if caption else "") + "<thead><tr>" + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{NB(c)}</td>" for c in r[1:]) + "</tr>" for r in rows) + "</tbody></table></div>")
def steps(*s): return '<ol class="steplist">' + "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in s) + "</ol>"
def ul(*s): return "<ul>" + "".join(f"<li>{x}</li>" for x in s) + "</ul>"
def tip(x): return f'<div class="callout"><p>{x}</p></div>'

SIZES = table(["One minute of", "Original", "High", "Medium (720p)", "Low (480p)"],
    [(n, f"{mb} MB", f"{after(mb,h,h)} MB", f"{after(mb,h,720)} MB", f"{after(mb,h,480)} MB") for n, h, mb in SOURCES],
    "Approximate size of a one-minute iPhone video, before and after Kompresso")
def FITS(limit):
    return table(["Recorded in", "High", "Medium (720p)", "Low (480p)"],
        [(n, fits(limit, after(mb,h,h)), fits(limit, after(mb,h,720)), fits(limit, after(mb,h,480))) for n, h, mb in SOURCES],
        f"Longest video that stays under {limit} MB, by preset")
HOW = "These are estimates, based on the sizes iPhones list in Settings › Camera › Record Video. Real videos vary a little. The <a href=\"../video-size-calculator.html\">calculator</a> works it out for yours."
WA = "https://faq.whatsapp.com/453914586839706"; WA2 = "https://faq.whatsapp.com/823886715479103"
DC = "https://support.discord.com/hc/en-us/articles/25444343291031-File-Attachments-FAQ"
GM = "https://support.google.com/mail/answer/6584"; IC = "https://support.apple.com/en-us/102198"; TG = "https://telegram.org/faq"
IM = "https://support.apple.com/en-us/127765"

# slug, title, description, h1, tag, name in links, card text, lead, quick answer, body, FAQ, related, sources, first published
G = []
def guide(slug, **k): G.append({"slug": slug, "published": "2026-07-07", "sources": [], **k})

guide("how-to-compress-a-video-on-iphone",
 title="How to Compress a Video on iPhone (3 Steps, Free)", tag="Start here", short="Compress a video on iPhone",
 desc=f"Make an iPhone video smaller in three steps. See how small a minute of 4K or 1080p gets with each preset, and which one to pick. Works on iPhone and iPad.",
 card="The whole process in three steps, with real sizes for each preset.",
 h1="How to compress a video on iPhone",
 lead="iPhone videos are large because they’re recorded in high quality. You can make one much smaller on the iPhone itself, without a computer and without uploading it anywhere.",
 quick=f"Open {A}, choose the video, pick a preset and tap <strong>Compress</strong>. <strong>Medium</strong> turns a minute of 4K at 60 fps from about 400 MB into about {a('4K at 60 fps',720)} MB. <strong>High</strong> keeps the resolution and saves about a quarter.",
 body="<h2>Compress a video in three steps</h2>" + steps(
   ("Choose your video", "Open Kompresso and tap to pick a video from Photos, or several at once. You can also share a video to Kompresso from another app (iOS 18 or later)."),
   ("Pick a preset", "High keeps the resolution, Medium scales to 720p, Low to 480p. Kompresso shows the new size before you start. For full control, switch to Advanced Options."),
   ("Compress, then save or share", "Save the smaller video to Photos or share it straight away. Turn on Delete Original if you want the space back."))
 + "<h2>How small will it get?</h2>" + SIZES + f"<p>{HOW}</p>"
 + "<h2>Which preset should I use?</h2>" + ul(
   "<strong>High</strong> for videos you want to keep. Same resolution, about 26% smaller for videos recorded in High Efficiency, and close to half for ones recorded in H.264.",
   "<strong>Medium</strong> for sharing. 720p looks clear on a phone, and 4K videos get over 90% smaller.",
   "<strong>Low</strong> when a long video has to fit under a small limit.")
 + "<h2>What Advanced Options can do</h2><p>Set the compression level, the resolution (720p, 1080p, 4K or original), the frame rate, the format (MP4, MOV or M4V) and the codec: H.265 for small files or H.264 for older devices. 1080p is a good middle ground for 4K videos: about "
 + f"{a('4K at 30 fps',1080)} MB for a minute recorded at 30 fps, instead of 170 MB.</p>"
 + f"<h2>Can I do it without an app?</h2><p>Yes, with iMovie or the Shortcuts app, if you only need a lower resolution now and then. <a href=\"compress-video-on-iphone-without-app.html\">Here’s how, and what they can’t do</a>.</p>",
 faq=[("Does compressing a video reduce its quality?", "A little, always: compression removes detail. With High the difference is hard to see, because the resolution stays the same. Medium and Low also reduce the resolution, which you notice more on a TV than on a phone."),
      ("Does the compressed video keep its date?", "Yes. Kompresso carries over the recording date and other details, so the video stays in its place in your library. You can turn that off with Preserve Metadata in Settings."),
      ("Is the original video deleted?", "Only if you turn on Delete Original. iOS then asks you to confirm, and the video stays in Recently Deleted until you remove it there."),
      ("Are my videos uploaded?", "No. The video is compressed on your iPhone, so it also works without an internet connection.")],
 related=["find-largest-videos-on-iphone", "reduce-video-file-size-without-losing-quality", "compress-4k-video-on-iphone", "video-size-limits"])

guide("video-size-limits", published=TODAY,
 title="Video Size Limits 2026: WhatsApp, Discord, Email, Telegram", tag="Reference", short="Video size limits by app",
 desc=f"The current maximum video size for WhatsApp (64–100 MB), Discord (20 MB), Gmail (25 MB), iCloud Mail and Telegram, with official sources.",
 card="WhatsApp, Discord, Gmail, iCloud Mail and Telegram in one table, with sources.",
 h1="Video size limits for WhatsApp, Discord, email and Telegram",
 lead=f"Every app has its own limit, and they change: Discord doubled its free limit in August 2026. This table has the current ones. Last checked in {CHECKED}.",
 quick="WhatsApp: <strong>64 MB</strong> is safe, up to 100 MB on fast connections. Discord: <strong>20 MB</strong> without Nitro. Gmail: <strong>25 MB</strong>. iCloud Mail: <strong>20 MB</strong>, or 5 GB with Mail Drop. Telegram: <strong>2 GB</strong>.",
 body="<h2>Maximum video size by app</h2>" + table(["App", "Limit", "Aim for"], [
   ("WhatsApp, as a video", "100 MB on fast connections, 64 MB on slow ones<small>Sent in 720p or 480p by default</small>", "64 MB"),
   ("WhatsApp, as a document", "2 GB<small>Sent as it is, not compressed again</small>", "2 GB"),
   ("Discord, free", "20 MB<small>Was 10 MB until August 2026</small>", "20 MB"),
   ("Discord, Nitro Basic", "50 MB", "50 MB"),
   ("Gmail", "25 MB<small>Larger files become a Google Drive link</small>", "18 MB"),
   ("iCloud Mail", "20 MB<small>Up to 5 GB with Mail Drop</small>", "14 MB"),
   ("Telegram", "2 GB<small>4 GB with Telegram Premium</small>", "2 GB"),
   ("iMessage", "Not published by Apple<small>Large videos often stall on mobile data</small>", "100 MB or less"),
   ("MMS (green bubbles)", "Set by the carrier<small>Often only 1 to 3 MB</small>", "1 MB")], f"Checked {CHECKED}. Sources below.")
 + "<h2>Why aim lower for email?</h2><p>Attachments are converted to text for sending, which makes them about a third larger. Many mail servers count that larger size, and the recipient’s server has a limit of its own. A video of up to 18 MB fits under 25 MB, and one of up to 14 MB under 20 MB.</p>"
 + "<h2>How long can a video be?</h2><p>Limits are about file size, not length, so it depends on how the video was recorded. With Kompresso’s Medium preset (720p):</p>"
 + table(["Recorded in", "Discord (20 MB)", "Email (18 MB)", "WhatsApp (64 MB)"], [(n, *(fits(l, after(mb,h,720)) for l in (DISCORD, EMAIL, WHATSAPP))) for n, h, mb in SOURCES], "Longest video that fits, compressed to 720p")
 + f"<p>{HOW}</p>",
 faq=[("What is the maximum video size on WhatsApp?", "WhatsApp’s help center gives 100 MB for fast connections and 64 MB for slow ones. Another of its pages says 64 MB on all platforms, so 64 MB is the size that always works. As a document, a video can be up to 2 GB."),
      ("What is Discord’s file size limit without Nitro?", "20 MB per file since August 2026. Before that it was 10 MB."),
      ("Why was my video rejected although it’s under the limit?", "For email, the encoded message is about a third larger than the file. In apps, a slow connection can also stop a large upload.")],
 sources=[("WhatsApp: How to send media", WA), ("WhatsApp: Can’t send longer videos", WA2), ("Discord: File Attachments FAQ", DC), ("Gmail: Attachment limits", GM), ("Apple: iCloud Mail limits", IC), ("Telegram FAQ", TG)],
 related=["compress-video-for-whatsapp-iphone", "compress-video-for-discord-iphone", "compress-video-for-email-iphone", "imessage-video-size-limit-iphone"])

guide("iphone-video-size-per-minute", published=TODAY,
 title="iPhone Video Size per Minute: 4K vs 1080p (Table)", tag="Reference", short="iPhone video size per minute",
 desc="How many MB one minute of iPhone video takes: 60 MB in 1080p at 30 fps, 170 MB in 4K at 30 fps, 400 MB in 4K at 60 fps. With sizes per hour and after compressing.",
 card="How much space 4K and 1080p take, per minute and per hour.",
 h1="How big is one minute of iPhone video?",
 lead="It depends on the resolution and the frame rate you record in. One setting can make a video almost seven times as large as another.",
 quick="In High Efficiency (HEVC), one minute takes about <strong>60 MB</strong> in 1080p at 30 fps, <strong>170 MB</strong> in 4K at 30 fps and <strong>400 MB</strong> in 4K at 60 fps.",
 body="<h2>iPhone video size by recording setting</h2>" + table(["Setting", "1 minute", "10 minutes", "1 hour", "Fits in 128 GB"],
   [(n, f"{mb} MB", f"{mb*10/1000:g} GB", f"{mb*60/1000:g} GB", f"about {round(128000/mb/60):d} hours") for n, _, mb in SOURCES], "High Efficiency (HEVC), without HDR")
 + "<p>These are the figures iPhones give in Settings › Camera › Record Video. HDR and busy scenes take somewhat more. ProRes is in another league: Apple says ProRes files are up to 30 times larger than HEVC files.</p>"
 + "<h2>And after compressing?</h2>" + SIZES + f"<p>{HOW}</p>"
 + "<h2>Which setting should I record in?</h2>" + ul(
   "<strong>1080p at 30 fps</strong> for everyday videos you’ll mostly watch and share on phones.",
   "<strong>4K at 30 fps</strong> for moments you’ll want to watch on a TV or crop later. Almost three times the space of 1080p.",
   "<strong>4K at 60 fps</strong> for sports and fast movement. It takes more than twice the space of 4K at 30 fps, so it’s worth switching back afterwards.")
 + "<p>To change it, open Settings › Camera › Record Video. Under Formats, High Efficiency gives the smaller files.</p>",
 faq=[("How many GB is an hour of 4K video on iPhone?", "About 10 GB at 30 fps and about 24 GB at 60 fps, recorded in High Efficiency."),
      ("Is 4K at 60 fps worth it?", "For fast movement, or if you want to slow the video down later. On a phone screen most people can’t tell it from 1080p, and it takes more than six times the space.")],
 sources=[("Apple: Change video recording settings on iPhone", "https://support.apple.com/guide/iphone/change-video-recording-settings-iphc1827d32f/ios"), ("Apple: About Apple ProRes on iPhone", "https://support.apple.com/en-us/109041")],
 related=["compress-4k-video-on-iphone", "find-largest-videos-on-iphone", "free-up-iphone-storage-compress-videos", "hevc-vs-h264"])

guide("find-largest-videos-on-iphone", published=TODAY,
 title="How to Find the Largest Videos on iPhone (Sort by Size)", tag="Storage", short="Find your largest videos",
 desc="Sort the videos on your iPhone by file size, find the ones that take up the most space, and shrink them instead of deleting them.",
 card="Sort your videos by file size and start with the ones that matter.",
 h1="How to find the largest videos on your iPhone",
 lead="A few long 4K videos often take up more space than everything else in Photos. Sorting by size shows them right away.",
 quick=f"Open {A}, tap to choose a video, and set <strong>Sort by</strong> to <strong>File Size</strong>. Your largest videos come first, each with its size.",
 body="<h2>Sort your videos by size</h2>" + steps(
   ("Open Kompresso’s video picker", "Kompresso reads the sizes of your videos on the device. With a large library, the first time can take a moment."),
   ("Sort by File Size", "The largest videos move to the top. You can also narrow it down to one album."),
   ("Select the ones to shrink", "Tap them, or drag across to select several. Videos you’ve already compressed have a badge, so you don’t do them twice."),
   ("Compress and delete the originals", "Pick a preset, compress, check the result, then turn on Delete Original."))
 + "<h2>Other ways to look</h2>" + ul(
   "<strong>One video:</strong> open it in Photos and swipe up. The size is in the details.",
   "<strong>The big picture:</strong> Settings › General › iPhone Storage shows how much Photos takes in total.")
 + "<h2>Which videos are worth compressing?</h2><p>Start with 4K at 60 fps: a minute takes about 400 MB. Ten minutes of it is 4 GB, and "
 + f"about {a('4K at 60 fps',1080)*10/1000:.2g} GB after scaling to 1080p. A short 1080p video isn’t worth the effort. If iCloud Photos is on, deleting an original removes it from all your devices, so keep a copy of anything irreplaceable.</p>",
 faq=[("Can the Photos app sort videos by size?", "Photos shows the size of a single video when you swipe up on it. To see all of them in order of size, use an app that can sort by it, such as Kompresso."),
      ("Does the space come back immediately?", "Not quite. Deleted videos stay in Recently Deleted in Photos. Delete them there too to get the space right away.")],
 related=["free-up-iphone-storage-compress-videos", "batch-compress-videos-on-iphone", "iphone-video-size-per-minute", "compress-4k-video-on-iphone"])

guide("compress-video-for-whatsapp-iphone",
 title="WhatsApp Video Size Limit (2026) and How to Fit It on iPhone", tag="WhatsApp", short="Compress for WhatsApp",
 desc="WhatsApp’s video limit is 64 MB on slow and 100 MB on fast connections, not 16 MB. See how many minutes fit, and how to compress a longer video on iPhone.",
 card="The real limit is 64 to 100 MB. See how many minutes fit.",
 h1="How to compress a video for WhatsApp on iPhone",
 lead="WhatsApp makes every video smaller before it sends it, and refuses the ones that are too large. If you compress it yourself first, you decide how it looks.",
 quick=f"Keep the video under <strong>64 MB</strong>. In {A}, choose <strong>Medium</strong> (720p), check the new size, compress, and share it to WhatsApp.",
 body="<h2>What is WhatsApp’s video size limit?</h2>" + ul(
   f'<strong>As a video:</strong> 100 MB in 720p on fast connections and 64 MB in 480p on slow ones, according to <a href="{WA}">WhatsApp’s help center</a>. <a href="{WA2}">Another help page</a> says 64 MB on all platforms, so 64 MB is the safe number.',
   "<strong>As a document:</strong> up to 2 GB, sent exactly as it is.",
   "<strong>In a status:</strong> up to 90 seconds.")
 + "<p>You’ll still find 16 MB in many places. That was the limit for years, but it’s out of date.</p>"
 + "<h2>How many minutes fit?</h2>" + FITS(WHATSAPP) + f"<p>{HOW}</p>"
 + "<h2>Compress a video for WhatsApp</h2>" + steps(
   ("Choose the video in Kompresso", "Or several at once."),
   ("Pick Medium", "720p is also what WhatsApp sends by default on a fast connection, so a higher resolution is often wasted."),
   ("Check the size", "If it’s still over 64 MB, choose Low, or lower the compression slider in Advanced Options."),
   ("Compress and share", "Tap Share Video and pick WhatsApp."))
 + "<h2>Send it in full quality</h2><p>To stop WhatsApp from compressing a video again, save it to Files and send it as a document. The other person has to download it first, so a smaller file still helps.</p>",
 faq=[("Why does WhatsApp make my videos blurry?", "It reduces the resolution and the bitrate to save data. Sending in HD helps, and so does sending the video as a document."),
      ("Should I use H.264 or H.265 for WhatsApp?", "If the other person has an older Android phone, H.264 is the safer choice. Otherwise H.265 looks better at the same size.")],
 sources=[("WhatsApp: How to send media", WA), ("WhatsApp: Can’t send longer videos", WA2)],
 related=["video-size-limits", "how-to-send-a-large-video-from-iphone", "hevc-vs-h264", "imessage-video-size-limit-iphone"])

guide("compress-video-for-discord-iphone",
 title="Discord File Size Limit: Get a Video Under 20 MB on iPhone", tag="Discord", short="Compress for Discord",
 desc="Discord’s free upload limit is 20 MB since August 2026 (it was 10 MB). See how long a video can be and how to compress one on iPhone to fit, without Nitro.",
 card="The free limit is now 20 MB. How to fit under it without Nitro.",
 h1="How to compress a video for Discord on iPhone",
 lead="Discord doubled its free upload limit to 20 MB in August 2026. That’s still only about three seconds of 4K at 60 fps, so most iPhone videos need to be compressed first.",
 quick=f"Get the video under <strong>20 MB</strong>. In {A}, choose <strong>Medium</strong> (720p), or <strong>Low</strong> (480p) for longer clips. Kompresso shows the new size before you start.",
 body="<h2>What is Discord’s file size limit?</h2>" + ul("<strong>Free:</strong> 20 MB per file", "<strong>Nitro Basic:</strong> 50 MB per file", "<strong>Nitro:</strong> 500 MB or more per file")
 + "<h2>How long can the clip be?</h2>" + FITS(DISCORD) + f"<p>{HOW}</p>"
 + "<h2>Get a video under 20 MB</h2>" + steps(
   ("Trim it first", "In Photos, tap Edit and drag the ends. Every second you cut leaves more quality for the rest."),
   ("Choose it in Kompresso and pick Medium", "720p is plenty for a clip watched inside Discord."),
   ("Check the size", "Still over 20 MB? Pick Low, or in Advanced Options lower the frame rate from 60 to 30 fps, which halves the data."),
   ("Compress and share", "Tap Share Video and choose Discord."))
 + "<h2>The clip doesn’t play for someone?</h2><p>Export it as MP4 with H.264 in Advanced Options. H.265 files are smaller, but not every computer and browser can play them.</p>",
 faq=[("Is Discord’s limit 8, 10, 20 or 25 MB?", "20 MB for free accounts since August 2026. The other numbers are earlier limits that many pages still show."),
      ("Can I send a longer video without Nitro?", "Yes, compress it further, split it into parts, or share a link from iCloud Drive or Google Drive.")],
 sources=[("Discord: File Attachments FAQ", DC)],
 related=["video-size-limits", "compress-video-for-whatsapp-iphone", "convert-video-to-mp4-iphone", "how-to-send-a-large-video-from-iphone"])

guide("compress-video-for-email-iphone",
 title="Video Too Big to Email on iPhone? Get It Under 25 MB", tag="Email", short="Compress for email",
 desc="Gmail allows 25 MB and iCloud Mail 20 MB, but encoding adds a third. Aim for 18 MB. See how long a video can be and how to compress one on iPhone.",
 card="Why to aim for 18 MB when the limit says 25 MB.",
 h1="How to compress a video for email on iPhone",
 lead="Most email services stop at 20 to 25 MB. That’s about four seconds of 4K at 60 fps, so nearly every iPhone video is too big as it is.",
 quick=f"Aim for <strong>18 MB</strong> or less. In {A}, choose <strong>Medium</strong>, or <strong>Low</strong> for more than about a minute, then tap Share Video and pick Mail or Gmail.",
 body="<h2>Email attachment limits</h2>" + ul(f'<strong>Gmail:</strong> <a href="{GM}">25 MB</a>. Larger files become a Google Drive link.', f'<strong>iCloud Mail:</strong> <a href="{IC}">20 MB</a>, or up to 5 GB with Mail Drop.', "<strong>Work and school accounts:</strong> set by the administrator, often lower.")
 + "<p>Why 18 MB? Attachments are converted to text for sending, which makes them about a third larger, and many mail servers count that larger size.</p>"
 + "<h2>How long can the video be?</h2>" + FITS(EMAIL) + f"<p>{HOW}</p>"
 + "<h2>Compress a video for email</h2>" + steps(
   ("Choose the video in Kompresso", "Trim it in Photos first if you only need a part."),
   ("Pick Medium or Low", "Watch the size at the top. Under 18 MB is safe for almost everyone."),
   ("Compress, then tap Share Video", "Pick Mail, Gmail or Outlook. The smaller video is attached to a new message."))
 + "<h2>When the video is just too long</h2><p>In the Mail app, iOS offers Mail Drop for large attachments: the video goes to iCloud and the other person gets a link that works for 30 days. A compressed video still uploads and downloads faster.</p>",
 faq=[("How do I send a video longer than five minutes by email?", "Use Mail Drop, or share a link from iCloud Drive or Google Drive. Compress it first, so it uploads faster."),
      ("Which format is safest for email?", "MP4 with H.264. It plays on practically every computer. You can choose both in Advanced Options.")],
 sources=[("Gmail: Attachment limits", GM), ("Apple: iCloud Mail limits", IC)],
 related=["video-size-limits", "how-to-send-a-large-video-from-iphone", "convert-video-to-mp4-iphone", "how-to-compress-a-video-on-iphone"])

guide("imessage-video-size-limit-iphone", published="2026-09-17",
 title="iMessage Video Size Limit: Why Your Video Won’t Send", tag="iMessage", short="iMessage video limit",
 desc="Apple doesn’t publish an iMessage video limit, but large videos often stall, and MMS allows only 1 to 3 MB. How to make a video small enough to send.",
 card="Why videos stall in Messages, and what to do about it.",
 h1="iMessage video size limit, and why your video won’t send",
 lead="Apple doesn’t publish a maximum. In practice it depends on your connection, and on whether the message goes out as iMessage or as a text.",
 quick=f"There’s no official iMessage limit, but videos over about 100 MB often stall. Green bubbles are far stricter: MMS usually allows 1 to 3 MB. Compress the video with {A} first, and send it over Wi-Fi.",
 body="<h2>Blue or green bubble?</h2>" + ul(
   "<strong>Blue (iMessage):</strong> large videos can work, but they take long and often fail on mobile data.",
   "<strong>Green (RCS):</strong> better quality than MMS, if both carriers support it.",
   "<strong>Green (MMS):</strong> the carrier sets the limit, often 1 to 3 MB. Videos arrive small and blurry.")
 + "<h2>What size to aim for</h2><p>For iMessage, well under 100 MB. With the Medium preset, that’s about "
 + f"{fits(100, a('1080p at 30 fps',720)).split(' min')[0]} minutes of a video recorded in 1080p at 30 fps. For MMS there’s hardly a way to make a video look good: send a link instead.</p>" + SIZES
 + "<h2>Make a video small enough to send</h2>" + steps(
   ("Choose the video in Kompresso", "Trim it in Photos first if you only need a part."),
   ("Pick Medium", "720p looks clear on any phone."),
   ("Compress and tap Share Video", "Pick Messages, and stay on Wi-Fi until it’s delivered."))
 + "<h2>Still not delivered?</h2>" + ul("Check that iMessage is on in Settings › Apps › Messages.", "Make sure there’s free storage: the video is copied before it’s sent.", "Restart the iPhone and try again on another network.", "Share an iCloud link: in Photos, tap Share, then Options, and choose iCloud Link."),
 faq=[("How long can an iMessage video be?", "There’s no limit on the length, only on what your connection manages. A long video in 720p goes through more easily than a short one in 4K."),
      ("Why do videos look bad on Android phones?", "Without RCS they’re sent as MMS, which squeezes them into a few megabytes. RCS, WhatsApp or a link keep the quality.")],
 related=["video-size-limits", "how-to-send-a-large-video-from-iphone", "compress-video-for-whatsapp-iphone", "how-to-compress-a-video-on-iphone"])

guide("how-to-send-a-large-video-from-iphone",
 title="How to Send a Large Video from iPhone (5 Ways)", tag="Sharing", short="Send a large video",
 desc="Video too large to send? Compress it, use AirDrop, share an iCloud link, use Mail Drop or send it as a document. Which way to pick, with the size limits.",
 card="Five ways, and which one fits your situation.",
 h1="How to send a large video from iPhone",
 lead="Which way is best depends on who gets it, and whether they need the full quality.",
 quick=f"To send it in a chat or an email, compress it first: {A}’s <strong>Medium</strong> preset makes 4K videos over 90% smaller. To keep the full quality, use AirDrop nearby or an iCloud link for everyone else.",
 body="<h2>Five ways to send a large video</h2>" + table(["Way", "Quality", "Best for"], [
   ("Compress it", "Slightly to clearly lower, you choose", "Chats, email, slow connections"),
   ("AirDrop", "Original", "Apple devices nearby"),
   ("iCloud Link", "Original", "Anyone, if you use iCloud Photos"),
   ("Mail Drop", "Original, up to 5 GB", "Email from an iCloud account"),
   ("As a document", "Original, up to 2 GB", "WhatsApp and Telegram")])
 + "<h2>Compress it first</h2>" + steps(
   ("Choose the video in Kompresso", "Or several at once."),
   ("Pick a preset", "Medium for chats, Low if it has to fit under a small limit."),
   ("Compress and share", "Tap Share Video and pick the app."))
 + "<h2>Send an iCloud link</h2><p>With iCloud Photos on, open the video in Photos, tap Share, then Options, and choose iCloud Link. The other person can watch and download it for 30 days, on any device.</p>"
 + "<h2>Size limits to know</h2>" + ul("WhatsApp: 64 MB is safe, up to 100 MB on fast connections", "Discord: 20 MB without Nitro", "Gmail: 25 MB, iCloud Mail: 20 MB", "Telegram: 2 GB")
 + '<p>The full list, with sources: <a href="video-size-limits.html">video size limits by app</a>.</p>',
 faq=[("How can I send a 10-minute video from my iPhone?", f"In 720p, ten minutes recorded in 1080p at 30 fps come to about {a('1080p at 30 fps',720)*10} MB, too much for WhatsApp as a video. Send it as a document, share an iCloud link, or choose Low, which makes it about {a('1080p at 30 fps',480)*10} MB."),
      ("Does AirDrop reduce the quality?", "No, the video arrives as it was recorded. If the other device can’t play HEVC, it’s converted to H.264.")],
 sources=[("Apple: iCloud Mail and Mail Drop limits", IC), ("WhatsApp: How to send media", WA), ("Telegram FAQ", TG)],
 related=["video-size-limits", "compress-video-for-whatsapp-iphone", "compress-video-for-email-iphone", "imessage-video-size-limit-iphone"])

guide("convert-video-to-mp4-iphone",
 title="How to Convert a Video to MP4 on iPhone (MOV, HEVC)", tag="Convert", short="Convert to MP4",
 desc="Convert an iPhone MOV or HEVC video to MP4 with H.264, so it plays on Windows, Android and older TVs. On the iPhone, without uploading it.",
 card="For videos that won’t play on Windows, Android or a TV.",
 h1="How to convert a video to MP4 on iPhone",
 lead="iPhones record MOV files with the HEVC codec. If a video won’t play on another device, it’s usually the codec, not the file extension.",
 quick=f"In {A}, open <strong>Advanced Options</strong>, set the format to <strong>MP4</strong> and the encoding to <strong>Universal (H.264)</strong>, then tap Compress.",
 body="<h2>Convert to MP4 in Kompresso</h2>" + steps(
   ("Choose the video", "Or several at once, to convert them together."),
   ("Open Advanced Options", "Set the format to MP4 and the encoding to Universal (H.264)."),
   ("Set the size", "Leave the resolution as it is to keep the picture, or lower it to make the file smaller too."),
   ("Tap Compress", "Save the MP4 to Photos or share it."))
 + "<h2>MOV, MP4, HEVC, H.264: what’s the difference?</h2><p>MOV and MP4 are containers: the box a video comes in. HEVC (also called H.265) and H.264 are codecs: the way the picture is stored. Renaming a MOV to MP4 changes only the label. A device that can’t decode HEVC still won’t play it.</p>"
 + table(["", "HEVC (H.265)", "H.264"], [("File size", "Smaller, up to half", "Larger"), ("Plays on", "Apple devices since 2017, most new phones and TVs", "Practically everything"), ("HDR", "Yes", "Converted to standard range")])
 + "<h2>Record in a compatible format from now on</h2><p>In Settings › Camera › Formats, choose Most Compatible. New videos are then recorded in H.264. They take more space, and 4K at 60 fps isn’t available in it.</p>",
 faq=[("Does converting to MP4 reduce the quality?", "Slightly, as the video is encoded again. H.264 also needs a higher bitrate than HEVC for the same quality, so don’t set the compression too low."),
      ("Is MP4 smaller than MOV?", "No. The container hardly matters for the size. The codec, the bitrate and the resolution do.")],
 related=["hevc-vs-h264", "how-to-compress-a-video-on-iphone", "compress-video-for-email-iphone", "reduce-video-file-size-without-losing-quality"])

guide("hevc-vs-h264", published=TODAY,
 title="HEVC vs H.264: Which Should You Use on iPhone?", tag="Explained", short="HEVC vs H.264",
 desc="HEVC (H.265) makes smaller files, H.264 plays everywhere. How much smaller, which devices play it, and which to choose when you compress an iPhone video.",
 card="Smaller files or plays everywhere: which one to choose.",
 h1="HEVC or H.264: which one should you use?",
 lead="Both are ways to store video. The newer one makes smaller files, the older one plays on more devices.",
 quick="Choose <strong>HEVC (H.265)</strong> for videos you keep or send to other iPhones. Choose <strong>H.264</strong> when the video has to play on any computer, website or TV.",
 body="<h2>The differences at a glance</h2>" + table(["", "HEVC (H.265)", "H.264"], [
   ("Size at the same quality", "Up to about half", "Larger"), ("Introduced", "2013, on iPhones since iOS 11", "2003"), ("Plays on", "Recent Apple, Android and Windows devices, most TVs since about 2016", "Practically every device and browser"),
   ("HDR", "Yes", "Not on iPhone videos"), ("In Kompresso", "Efficient", "Universal")])
 + "<h2>How much smaller is HEVC really?</h2><p>Up to half is the usual claim, and it depends on the video. With Kompresso’s High preset, a 100 MB H.264 video comes out at about 52 MB. The same preset takes a video that’s already in HEVC from 100 to about 74 MB.</p>"
 + "<h2>Which codec is my video in?</h2><p>Open it in Photos and swipe up. The details show HEVC or H.264 beside the resolution. New iPhone videos are in HEVC unless Settings › Camera › Formats is set to Most Compatible.</p>"
 + "<h2>When H.264 is the better choice</h2>" + ul("The video won’t play on a Windows PC, or has sound but no picture.", "You upload it to a website that rejects HEVC.", "You don’t know what the other person will watch it on."),
 faq=[("Are HEVC and H.265 the same?", "Yes. HEVC is the name and H.265 the number of the same standard."),
      ("Does HEVC look worse than H.264?", "No. At the same file size it usually looks better.")],
 related=["convert-video-to-mp4-iphone", "reduce-video-file-size-without-losing-quality", "how-to-compress-a-video-on-iphone", "iphone-video-size-per-minute"])

guide("compress-4k-video-on-iphone",
 title="How to Compress 4K Video on iPhone (Real Sizes)", tag="4K", short="Compress 4K video",
 desc=f"One minute of 4K at 60 fps takes 400 MB. Scale it to 1080p and it’s about {a('4K at 60 fps',1080)} MB, or keep 4K and save a quarter. How to choose, on iPhone.",
 card="Keep 4K or scale it down? What each choice saves.",
 h1="How to compress 4K video on iPhone",
 lead="A 4K picture has four times the pixels of 1080p. That’s great on a TV, and mostly invisible on a phone.",
 quick=f"To save the most, scale it down: in {A}, 1080p turns a minute of 4K at 60 fps from 400 MB into about <strong>{a('4K at 60 fps',1080)} MB</strong>. To keep 4K, choose <strong>High</strong>: about {a('4K at 60 fps',2160)} MB.",
 body="<h2>How small does 4K get?</h2>" + table(["One minute of", "Original", "Stay in 4K (High)", "1080p", "720p (Medium)"], [(n, f"{mb} MB", *(f"{after(mb,h,t)} MB" for t in (2160, 1080, 720))) for n, h, mb in SOURCES if h == 2160], "Approximate sizes with Kompresso’s standard compression")
 + f"<p>{HOW}</p>"
 + "<h2>Compress a 4K video</h2>" + steps(
   ("Choose the video in Kompresso", "Sort by File Size to see the largest ones first."),
   ("Pick High or Medium, or set 1080p", "High stays in 4K and Medium goes to 720p. For 1080p, open Advanced Options and choose Full HD."),
   ("Compress and compare", "Play the result before you delete the original."))
 + "<h2>Does it still look good?</h2><p>Yes. With High you’ll hardly see a difference, even on a TV. In 1080p a 4K video still looks sharp on a phone or a laptop.</p>"
 + "<p>In short: for a TV, stay in 4K. For phones and sharing, 1080p is enough.</p>",
 faq=[("Is it better to lower the resolution or the bitrate?", "For a small saving, the bitrate. To make a 4K video much smaller, the resolution: a clean 1080p picture looks better than a 4K one with too little data."),
      ("Does Kompresso keep HDR?", "Yes, with H.265. With H.264 the colors are converted to standard range, so they look right on every screen.")],
 related=["iphone-video-size-per-minute", "reduce-video-file-size-without-losing-quality", "find-largest-videos-on-iphone", "free-up-iphone-storage-compress-videos"])

guide("reduce-video-file-size-without-losing-quality",
 title="Reduce Video Size Without Losing Quality on iPhone", tag="Quality", short="Keep the quality",
 desc="Can you compress a video without losing quality? Not entirely, but you can make the difference invisible. The settings that matter, in the right order.",
 card="What “no quality loss” really means, and the settings that get close.",
 h1="How to reduce video size without losing quality",
 lead="Strictly speaking, you can’t: every compressor removes something. What you can do is remove what nobody sees.",
 quick=f"Keep the resolution and lower only the bitrate. In {A}, that’s the <strong>High</strong> preset: about 26% smaller for iPhone videos in HEVC, about 48% for H.264 ones, with a difference that’s hard to see.",
 body="<h2>The four things that decide the size</h2>" + table(["Change", "Effect on the size", "What you notice"], [
   ("H.264 to HEVC", "About 30% smaller", "Nothing"),
   ("Lower the bitrate a little", "About 26% smaller", "Hardly anything"),
   ("60 to 30 fps", "Half", "Fast movement is less smooth"),
   ("4K to 1080p", "A quarter", "Softer on a TV, not on a phone"),
   ("1080p to 720p", "Less than half", "Softer on a computer")], "In the order to try them")
 + "<h2>Settings for the best quality</h2>" + steps(
   ("Start with High", "It keeps the resolution and the frame rate, and uses HEVC."),
   ("Still too large? Open Advanced Options", "Lower the frame rate to 30 fps if nothing moves fast."),
   ("Then the resolution", "From 4K to 1080p is the step you’re least likely to notice."),
   ("Lower the slider last", "Too little data makes blocks and smears, and those are more visible than a lower resolution."))
 + "<h2>See it for yourself</h2><p>Compress one video with High and play both versions side by side. If you can’t tell them apart, you’ve found your setting. If you want an even smaller file, go one step down.</p>"
 + "<h2>What to avoid</h2>" + ul("Compressing the same video again and again. Each time costs quality, so always start from the original.", "Making a video larger than it was, from 1080p to 4K. It adds size, not detail."),
 faq=[("Is there lossless video compression on iPhone?", "Not in a useful way. Lossless video files are larger than what your iPhone records, not smaller."),
      ("Why does a compressed video look blocky?", "It doesn’t have enough data for its resolution. Use a higher compression setting, or a lower resolution.")],
 related=["compress-4k-video-on-iphone", "hevc-vs-h264", "how-to-compress-a-video-on-iphone", "iphone-video-size-per-minute"])

guide("free-up-iphone-storage-compress-videos",
 title="iPhone Storage Full? Free Up Space Without Deleting Videos", tag="Storage", short="Free up storage",
 desc="Shrink your largest videos instead of deleting them. How much space you get back, how to compress many at once, and the step most people forget.",
 card="Get gigabytes back and keep every video.",
 h1="How to free up iPhone storage without deleting your videos",
 lead="When storage runs out, it’s usually the videos. You don’t have to choose which memories to delete: make them smaller.",
 quick=f"In {A}, sort your videos by size, select the largest, choose <strong>Medium</strong> or 1080p, compress, and turn on <strong>Delete Original</strong>. Then empty Recently Deleted in Photos.",
 body="<h2>How much space can I get back?</h2>" + table(["Ten minutes of", "Now", "In 1080p", "Space back"], [(n, f"{mb/100:g} GB", f"{after(mb,h,1080)/100:.2g} GB", f"{(mb-after(mb,h,1080))/100:.2g} GB") for n, h, mb in SOURCES], "Approximate, with Kompresso’s standard compression")
 + f"<p>{HOW}</p>"
 + "<h2>Free up space, step by step</h2>" + steps(
   ("Sort your videos by size", "In Kompresso’s picker, set Sort by to File Size."),
   ("Select the largest", "Drag across them to select several."),
   ("Pick a preset and compress", "Compressing needs some free space for the new files. If there’s hardly any left, start with one or two videos."),
   ("Check, then delete the originals", "Turn on Delete Original. iOS asks you to confirm."),
   ("Empty Recently Deleted", "This is the step most people forget. In Photos, open Recently Deleted and remove the videos there. Only then is the space free."))
 + "<h2>Does iCloud help?</h2><p>With Optimize iPhone Storage on, in Settings › your name › iCloud › Photos, the originals stay in iCloud and your iPhone keeps small versions. That frees up the iPhone but fills iCloud. Smaller videos help with both.</p>",
 faq=[("Will I lose my videos?", "No. The compressed video is saved to Photos before the original can be deleted, and a deleted original stays in Recently Deleted at first."),
      ("Do the compressed videos keep their dates?", "Yes, as long as Preserve Metadata is on in Kompresso’s settings, which it is by default. Check one video before you delete a lot of originals."),
      ("Why is my storage still full after compressing?", "The originals are probably still in Recently Deleted. iOS can also take a few minutes to update the number.")],
 related=["find-largest-videos-on-iphone", "batch-compress-videos-on-iphone", "iphone-video-size-per-minute", "compress-4k-video-on-iphone"])

guide("batch-compress-videos-on-iphone",
 title="How to Compress Multiple Videos at Once on iPhone", tag="Batch", short="Compress many at once",
 desc="Select several iPhone videos, use one setting for all or a different one for each, and compress them in one go, even in the background.",
 card="One setting for all, or a different one for each video.",
 h1="How to compress multiple videos at once on iPhone",
 lead="Going through videos one by one is tedious. Select them all, set them up once, and let the iPhone do the rest.",
 quick=f"In {A}, drag across your videos to select them, pick a preset for all of them and tap <strong>Compress</strong>. The free version compresses a few at a time, Kompresso+ any number.",
 body="<h2>Compress several videos in one go</h2>" + steps(
   ("Select the videos", "In Kompresso’s picker, tap them or drag across, as in Photos. Sort by File Size to begin with the largest."),
   ("Use one setting for all, or one for each", "By default a preset applies to every video. Switch the mode at the top to set up each video on its own."),
   ("Check the total", "Kompresso shows the size of the whole selection before and after."),
   ("Compress", "The videos are compressed one after another. Then save or share them all together."))
 + '<h2>Large batches and leaving the app</h2><p>A long batch takes time. With Kompresso+ on iOS 26 or later it goes on while you use other apps, and the progress shows as a Live Activity: <a href="compress-video-in-background-iphone.html">compress videos in the background</a>.</p>'
 + "<h2>Tips for large batches</h2>" + ul("Plug the iPhone in and take it out of a thick case. A hot iPhone compresses more slowly.", "Make sure there’s room for the new files. Kompresso warns you if there isn’t.", "If one video fails, the others are still saved, and you can try that one again."),
 faq=[("How many videos can I compress at once?", "With Kompresso+ as many as you like. The free version handles a few per batch."),
      ("Can each video have its own settings?", "Yes. Switch from the unified to the individual mode and swipe through the videos.")],
 related=["compress-video-in-background-iphone", "compress-video-faster-iphone", "find-largest-videos-on-iphone", "free-up-iphone-storage-compress-videos", "how-to-compress-a-video-on-iphone"])

guide("compress-video-in-background-iphone", published=TODAY,
 title="Compress Videos in the Background on iPhone (iOS 26)", tag="iOS 26", short="Compress in the background",
 desc="From iOS 26, Kompresso can keep compressing while you use other apps, with the progress in the Dynamic Island. How to turn it on, and what to expect.",
 card="Keep using your iPhone while it works, with a Live Activity.",
 h1="How to compress videos in the background on iPhone",
 lead="iPhones used to stop an app’s work soon after you left it. Since iOS 26, apps can finish a long task you started, and Kompresso uses that for your videos.",
 quick="Start a compression in Kompresso, tap <strong>Continue in Background</strong>, and use other apps. The progress stays in view as a Live Activity. It needs Kompresso+ and iOS 26 or iPadOS 26.",
 body="<h2>Turn it on</h2>" + steps(
   ("Start compressing", "Choose your videos, pick a preset and tap Compress."),
   ("Tap the button below the progress", "Or turn on Background Video Processing in Settings › Kompresso+ Features, and it’s on for every compression."),
   ("Leave the app", "Once Kompresso says you can leave, go and do something else."),
   ("Watch the progress", "It’s in the Dynamic Island on iPhones that have one, and on the Lock Screen."))
 + "<h2>Good to know</h2>" + ul(
   "It may be a little slower than with the app open, because iOS gives apps in the background less power.",
   "You can stop it from the Live Activity at any time. Videos that are already done are kept.",
   "If iOS needs the resources for something else, it can end the task. Kompresso then carries on with the video it was at when you come back.",
   "Without it, a compression only survives a short trip out of the app, about 30 seconds."),
 faq=[("Does it work with the screen locked?", "Yes. The progress shows on the Lock Screen."),
      ("Which iPhones support it?", "Every iPhone that runs iOS 26. On models without a Dynamic Island the Live Activity is on the Lock Screen.")],
 related=["batch-compress-videos-on-iphone", "compress-video-faster-iphone", "how-to-compress-a-video-on-iphone", "free-up-iphone-storage-compress-videos"])

guide("compress-video-on-iphone-without-app", published=TODAY,
 title="Compress a Video on iPhone Without an Extra App (2 Ways)", tag="Built in", short="Without an extra app",
 desc="How to make a video smaller with iMovie or the Shortcuts app, what they can’t do, and when a video compressor is worth it.",
 card="With iMovie or Shortcuts, and where they stop.",
 h1="How to compress a video on iPhone without an extra app",
 lead="Photos can trim a video but not compress it. Two free Apple apps can: iMovie and Shortcuts.",
 quick="Open the video in <strong>iMovie</strong> and export it in a lower resolution, or build a shortcut with the <strong>Encode Media</strong> action. Both only let you choose a resolution, not a file size.",
 body="<h2>With iMovie</h2>" + f'<p>This is <a href="{IM}">Apple’s own suggestion</a>.</p>' + steps(
   ("Create a new movie with your video", "Open iMovie, start a movie project and add the video."),
   ("Tap Done, then Share", "Tap Options to choose the resolution."),
   ("Choose a lower resolution and save", "Apple suggests 540p for social media and 360p for text messages."))
 + "<h2>With Shortcuts</h2>" + steps(
   ("Create a shortcut", "Add the Encode Media action, and let it take videos from the share sheet."),
   ("Set the size", "Choose a fixed size such as 1280×720, or Ask Each Time."),
   ("Add Save to Photo Album", "From then on, share a video from Photos and pick your shortcut."))
 + "<h2>Where they stop</h2>" + table(["", "iMovie", "Shortcuts", "Kompresso"], [
   ("Choose the resolution", "Yes", "Yes", "Yes"), ("Set the bitrate", "No", "No", "Yes"),
   ("Several videos at once", "No", "Yes, with some setup", "Yes"), ("Sort videos by size", "No", "No", "Yes"), ("Price", "Free", "Free", "Free, Kompresso+ optional")])
 + f"<p>For one video now and then, iMovie is enough. If a video has to fit under a limit, or you want to clear out your storage, {A} is quicker, because it shows the size before you start.</p>",
 faq=[("Can the Photos app compress a video?", "No. It can trim and crop, but there’s no setting for the file size."),
      ("Are online video compressors a good idea?", "They work, but you upload the video to someone else’s server and download it again. With a large video that takes longer than compressing it on the iPhone.")],
 sources=[("Apple: Compress a video on iPhone", IM)],
 related=["how-to-compress-a-video-on-iphone", "reduce-video-file-size-without-losing-quality", "video-size-limits", "how-to-send-a-large-video-from-iphone"])

guide("compress-screen-recording-iphone", published=TODAY,
 title="How to Make an iPhone Screen Recording Smaller", tag="Screen recording", short="Shrink a screen recording",
 desc="iPhone screen recordings can be huge for what they show. How to make one small enough for a bug report, a chat or an upload form, with the text still readable.",
 card="Small enough for a bug report or a chat, and still readable.",
 h1="How to make an iPhone screen recording smaller",
 lead="Screen recordings are recorded at your iPhone’s full screen resolution, although most of the picture hardly moves. That leaves a lot to save.",
 quick=f"Choose the recording in {A} and pick <strong>High</strong>. If it’s still too large, pick <strong>Medium</strong>, and check that small text is still readable.",
 body="<h2>Compress a screen recording</h2>" + steps(
   ("Trim it in Photos first", "Tap Edit and cut off the beginning, where you open Control Center, and the end."),
   ("Choose it in Kompresso", "Start with High, which keeps the full resolution."),
   ("Lower the frame rate if you can", "In Advanced Options, 30 fps is enough to show how an app works. For games, keep 60."),
   ("Check the size, then compress", "Kompresso shows it before you start."))
 + "<h2>How do I keep text readable?</h2><p>Text suffers from a lower resolution before anything else does. Keep the resolution and lower the compression slider or the frame rate instead. Use 720p only if you can read the small text in the result.</p>"
 + "<h2>Which format should I use?</h2>" + ul("<strong>MP4 with H.264</strong> for bug trackers, upload forms and Windows PCs.", "<strong>H.265</strong> for sending it to other iPhones or keeping it. It’s smaller."),
 faq=[("Why is my screen recording so large?", "It has the full resolution of your screen, and fast movement such as scrolling or games needs a lot of data."),
      ("Can I record the screen in a lower quality?", "iOS has no setting for the resolution of screen recordings, so compressing it afterwards is the way to go.")],
 related=["convert-video-to-mp4-iphone", "compress-video-for-discord-iphone", "video-size-limits", "how-to-compress-a-video-on-iphone"])

HB = "https://handbrake.fr/"
guide("handbrake-for-iphone", published=TODAY,
 title="HandBrake for iPhone: Is There One, and What to Use", tag="Alternative", short="HandBrake for iPhone",
 desc="HandBrake runs on Mac, Windows and Linux, but there’s no version for iPhone or iPad. What to use instead, and when moving the video to a computer is worth it.",
 card="There’s no HandBrake app for iPhone. What to use instead.",
 h1="Is there a HandBrake for iPhone?",
 lead="HandBrake is the best-known free video converter on computers. On an iPhone you need something else.",
 quick=f"No. <a href=\"{HB}\">HandBrake</a> is for Mac, Windows and Linux only. On iPhone and iPad, {A} covers the same everyday jobs: a smaller file, another resolution or frame rate, HEVC or H.264, and several videos at once.",
 body="<h2>HandBrake and Kompresso compared</h2>" + table(["", "HandBrake", "Kompresso"], [
   ("Runs on", "Mac, Windows, Linux", "iPhone, iPad"), ("Price", "Free, open source", "Free, Kompresso+ optional"),
   ("Codecs", "H.264, H.265, AV1 and more", "H.264, H.265"), ("Several videos at once", "Yes", "Yes"),
   ("Shows the size first", "No", "Yes, as an estimate"), ("Subtitles and audio tracks", "Yes", "No"), ("Video source", "Files, DVDs", "Photos, Files, other apps")])
 + "<h2>When a computer is worth it</h2>" + ul("You want AV1, subtitles or several audio tracks.", "You want to fine-tune the encoder itself.", "The video is on the computer anyway.")
 + "<h2>When the iPhone is quicker</h2><p>If the video is on your iPhone and should stay there, there’s no need to move it to a computer and back. The iPhone’s video hardware compresses it right where it is, and the result goes straight to Photos or into a chat.</p>",
 faq=[("Is Kompresso made by the HandBrake team?", "No. Kompresso is an independent app, and it uses Apple’s own video encoder."),
      ("Can I use my HandBrake presets on iPhone?", "No. But you can set the same basics by hand: resolution, frame rate, codec and format.")],
 sources=[("HandBrake", HB)],
 related=["how-to-compress-a-video-on-iphone", "hevc-vs-h264", "convert-video-to-mp4-iphone", "batch-compress-videos-on-iphone"])

guide("compress-video-faster-iphone", published=TODAY,
 title="How to Compress Videos Faster on iPhone", tag="Speed", short="Compress videos faster",
 desc=f"Four simple ways to compress videos faster on iPhone: FastTrack, which is up to {FASTER}% faster, the right resolution, a cool phone, and compressing in the background.",
 card="Four simple ways to spend less time waiting.",
 h1="How to compress videos faster on iPhone",
 lead="A long video can take a while. These four things make the biggest difference.",
 quick=f"Turn on <strong>FastTrack</strong> in {A} to compress up to {FASTER}% faster, choose 1080p instead of 4K if you don’t need the full resolution, and keep your iPhone cool.",
 body="<h2>Four ways to save time</h2>" + steps(
   ("Turn on FastTrack", "Open Settings › Kompresso+ Features in Kompresso and turn on FastTrack Engine. You only do it once. You’ll notice it most when a video keeps its resolution."),
   ("Choose a lower resolution", "1080p is done much sooner than 4K, and still looks great on a phone."),
   ("Keep your iPhone cool", "A hot iPhone slows down. Take it out of a thick case for a large batch, and keep it out of the sun."),
   ("Compress many videos in one go", "Select them all and start once, instead of waiting for each one."))
 + f"<h2>How much faster is FastTrack?</h2><p>Up to {FASTER}% faster. On an iPhone 16 Pro, a 30-second video kept in 4K was ready in {FAST} seconds with FastTrack, and in {NORMAL} seconds without it. It’s part of Kompresso+.</p>"
 + '<h2>Or don’t wait at all</h2><p>With Kompresso+ on iOS 26, your videos keep compressing <a href="compress-video-in-background-iphone.html">in the background</a> while you use other apps.</p>',
 faq=[("Does FastTrack reduce the quality?", "You won’t notice a difference. The files are the same size, too."),
      ("Is a larger file slower to compress?", "Not necessarily. A long video usually takes longer than a short one, even if the short one is a larger file."),
      ("Is FastTrack on by default?", "No. You turn it on once, and it’s used from then on.")],
 related=["compress-video-in-background-iphone", "batch-compress-videos-on-iphone", "compress-4k-video-on-iphone", "how-to-compress-a-video-on-iphone"])
