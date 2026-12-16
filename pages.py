"""Service and about pages for the Emerald Dating site (rendered by build.py).

Each page: slug, nav (short link text), title, desc, eyebrow, h1, lede, service (schema serviceType or None),
sections [(h2, html)], faqs [(question, answer)].
House style: no em dashes, en dashes or double hyphens. No public prices. The only guarantee is the profile results guarantee.
"""

GUARANTEE = "16+ new quality matches in your first 7 days after we rebuild your profile, or your money back"

PAGES = [
    {
        "slug": "dating-app-management",
        "nav": "Dating app management",
        "title": "Dating App Management for Men | Emerald Dating",
        "desc": "Done-for-you dating app management for busy men. A US-based team rebuilds your profile, runs Hinge, Bumble and Tinder in your voice and books your dates.",
        "eyebrow": "Dating app management",
        "h1": "Dating app management for busy men",
        "lede": "Emerald Dating is a done-for-you dating app management service. A US-based team led by David, the founder, rebuilds your profile, runs Hinge, Bumble and Tinder in your voice, and books dates you have approved. You show up.",
        "service": "Dating app management",
        "sections": [
            ("What dating app management is",
             "<p>Dating app management means someone else does the daily work of online dating for you: choosing and ordering photos, writing prompts and bios, swiping, sending openers, keeping conversations alive and getting a date on the calendar. It is sometimes called a dating concierge, a virtual dating assistant or dating profile management.</p>"
             "<p>It is not matchmaking. A matchmaker introduces you to people from a private database. We work inside the apps you already use, where the largest number of single women actually are.</p>"),
            ("What we do, step by step",
             "<ol><li><b>Rebuild your profile.</b> We pick and order your best photos, rewrite your prompts and bio, and tune your settings on each app.</li>"
             "<li><b>Swipe for your type.</b> We learn who you want to meet and swipe with that in mind every day.</li>"
             "<li><b>Message in your voice.</b> We send specific openers and keep good conversations moving toward a plan.</li>"
             "<li><b>Send matches for your approval.</b> You decide who you want to meet.</li>"
             "<li><b>Coordinate the date.</b> We agree a time and place and put it on your calendar.</li></ol>"),
            ("Who it is for",
             "<p>Busy professional men in the US and Canada who want more and better dates but do not have an hour a day to spend on apps. Most clients know what to do. They do not have the time to do it consistently, and consistency is what the apps reward.</p>"),
            ("Who works on your account",
             "<p>A small, US-based team led by David, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots. Your apps, matches and conversations stay private.</p>"),
            ("Guarantee and pricing",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> If your profile already performs well and you mainly want your time back, there is nothing to fix, so the guarantee is not needed and we tell you that before you start. Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"
             "<p>Pricing is custom because no two clients get the same plan. See <a href=\"/pricing/\">how pricing works</a>, or text David for a quote.</p>"),
        ],
        "faqs": [
            ("What is dating app management?", "Dating app management is a done-for-you service where a team runs your dating apps for you: profile, swiping, messaging and scheduling. Emerald Dating does this on Hinge, Bumble and Tinder for busy men."),
            ("Is dating app management the same as matchmaking?", "No. A matchmaker introduces you to people from a private database. Dating app management works inside the apps you already use, such as Hinge, Bumble and Tinder."),
            ("Who runs my dating apps at Emerald Dating?", "A small, US-based team led by David, the founder, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots."),
            ("Does Emerald Dating have a guarantee?", f"Yes, a profile results guarantee: {GUARANTEE}. It applies when Emerald Dating rebuilds your profile."),
            ("How much does dating app management cost?", "Emerald Dating's pricing is custom. Your plan is built around your goals, your city, your schedule and the apps you want run. Text David at (407) 718-9695 for a quote."),
        ],
    },
    {
        "slug": "hinge-management",
        "nav": "Hinge management",
        "title": "Hinge Profile Management for Men | Emerald Dating",
        "desc": "Hinge management for busy men: we rebuild your photos and prompts, send likes with comments, message your matches in your voice and book the dates.",
        "eyebrow": "Hinge management",
        "h1": "Hinge management, done for you",
        "lede": "Hinge rewards effort: good photos, specific prompts and a thoughtful comment with every like. That is exactly the work busy men skip. We do it for you every day.",
        "service": "Hinge profile management",
        "sections": [
            ("Why Hinge takes real work",
             "<p>Hinge is built around your profile. Every profile needs six photos and three written prompts, and likes land best when they come with a comment on something specific. A like with no comment is easy to ignore.</p>"
             "<p>For most established men, Hinge is where the right women are. It is also the app where a lazy profile gets punished fastest.</p>"),
            ("What we handle on Hinge",
             "<ul><li><b>Photos:</b> we choose and order your six, starting with a clear solo shot of your face.</li>"
             "<li><b>Prompts:</b> we pick three prompts that work as a set and write answers that are easy to reply to.</li>"
             "<li><b>Likes with comments:</b> we send likes with a short, specific opener instead of an empty like.</li>"
             "<li><b>Conversations:</b> we reply in your voice and move good chats toward a plan.</li>"
             "<li><b>Dates:</b> we coordinate the dates you approve and put them on your calendar.</li></ul>"),
            ("Guides if you want to do it yourself",
             "<p>We publish everything we know. Start with <a href=\"/best-hinge-prompts-for-guys/\">the best Hinge prompts for guys</a>, <a href=\"/hinge-opening-lines/\">Hinge opening lines</a>, <a href=\"/hinge-face-check/\">how to pass Hinge Face Check</a> and <a href=\"/is-hinge-plus-worth-it/\">whether Hinge+ is worth it</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone manage my Hinge profile for me?", "Yes. Emerald Dating rebuilds your Hinge photos and prompts, sends likes with comments, messages your matches in your voice and coordinates dates you approve."),
            ("What does Hinge management include?", "Photo selection and ordering, prompt writing, daily likes with comments, messaging in your voice and date scheduling, handled by a US-based team."),
            ("Is Hinge good for men over 30?", "Yes. Hinge's prompt and comment format rewards men who can show some personality, and it is usually the best starting app for established men."),
            ("How fast will my Hinge results improve?", f"Emerald Dating's profile results guarantee is {GUARANTEE}. Individual results vary."),
        ],
    },
    {
        "slug": "tinder-management",
        "nav": "Tinder management",
        "title": "Tinder Profile Management for Men | Emerald Dating",
        "desc": "Tinder management for busy men: stronger photos, a clear bio, selective daily swiping, messaging in your voice and dates booked for you.",
        "eyebrow": "Tinder management",
        "h1": "Tinder management, done for you",
        "lede": "Tinder still has the biggest pool of any dating app. Getting good dates out of it takes strong photos, selective swiping and fast follow up. We run all three for you.",
        "service": "Tinder profile management",
        "sections": [
            ("Why Tinder is hard for men",
             "<p>Tinder is photo first and crowded. A weak first photo means most women never read the rest of your profile. Swiping right on everyone does not help either, because it tells the app nothing useful about who you want to meet.</p>"),
            ("What we handle on Tinder",
             "<ul><li><b>Photos:</b> we choose a lead photo and a set that shows your face, your build and your life.</li>"
             "<li><b>Bio:</b> a short, specific bio that says what you want.</li>"
             "<li><b>Swiping:</b> selective daily swiping for your type.</li>"
             "<li><b>Messaging:</b> openers that reference her profile, sent the day you match, and chats that move toward a plan.</li>"
             "<li><b>Dates:</b> we coordinate the dates you approve.</li></ul>"),
            ("Guides if you want to do it yourself",
             "<p>Read <a href=\"/how-to-get-more-matches-on-tinder/\">how to get more matches on Tinder</a>, <a href=\"/dating-profile-pictures-for-men/\">the six dating profile pictures every man needs</a>, <a href=\"/dating-app-bio-for-men/\">the dating app bio formula</a> and <a href=\"/hinge-vs-tinder-for-men/\">Hinge vs Tinder for men</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone run my Tinder for me?", "Yes. Emerald Dating rebuilds your Tinder photos and bio, swipes selectively for your type, messages matches in your voice and coordinates dates you approve."),
            ("Why am I not getting matches on Tinder?", "Usually the first photo and the profile, not the amount of swiping. Tinder is photo first, so a weak lead photo means the rest of the profile is never seen."),
            ("Does swiping right on everyone get more Tinder matches?", "No. It tells the app nothing useful about who you want to meet and fills your matches with people who are a poor fit."),
            ("Is Tinder worth it for men who want a relationship?", "It can be. Tinder has the largest pool and plenty of people on it want relationships, but it takes more sorting than Hinge."),
        ],
    },
    {
        "slug": "bumble-management",
        "nav": "Bumble management",
        "title": "Bumble Profile Management for Men | Emerald Dating",
        "desc": "Bumble management for busy men: profile rebuild, one strong opener for every match, replies in your voice and dates booked onto your calendar.",
        "eyebrow": "Bumble management",
        "h1": "Bumble management, done for you",
        "lede": "Bumble changed its rules: men can now send the first message, but you get one opener until she replies. One message has to count. We write it, send it and handle everything after.",
        "service": "Bumble profile management",
        "sections": [
            ("What changed on Bumble",
             "<p>Bumble ended its women message first rule in 2026. Either person can start the chat, a man gets one opener until she replies, and the reply window is 72 hours. That is good news for men who write well and bad news for men who send \"hey\".</p>"),
            ("What we handle on Bumble",
             "<ul><li><b>Profile:</b> photos, bio and prompts rebuilt so she has something to respond to.</li>"
             "<li><b>The opener:</b> one specific message for every match, built on a detail from her profile and sent the day you match.</li>"
             "<li><b>Conversations:</b> replies in your voice that move toward a date within a handful of messages.</li>"
             "<li><b>Dates:</b> we coordinate the dates you approve.</li></ul>"),
            ("Guides if you want to do it yourself",
             "<p>Read <a href=\"/bumble-men-message-first/\">how to write the Bumble opener</a>, <a href=\"/bumble-handles/\">how to use Bumble Handles</a>, <a href=\"/bumble-bee-ai-matchmaker/\">what Bumble Bee AI means for men</a> and <a href=\"/hinge-vs-bumble-for-men/\">Hinge vs Bumble for men</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone manage my Bumble account for me?", "Yes. Emerald Dating rebuilds your Bumble profile, writes and sends the opener for each match, replies in your voice and coordinates dates you approve."),
            ("Can men message first on Bumble?", "Yes. Since 2026 men can send the first message on Bumble, with one opener until she replies and a 72 hour reply window."),
            ("What should a man's Bumble opener say?", "Reference one specific detail from her photos or prompts, keep it short and end with an easy question."),
            ("Is Bumble still worth using for men?", "As a second app, yes. Run it alongside Hinge and judge it on how many dates it produces."),
        ],
    },
    {
        "slug": "dating-profile-optimization",
        "nav": "Profile optimization",
        "title": "Dating Profile Optimization for Men | Emerald Dating",
        "desc": "Dating profile optimization for men: we pick and order your photos, rewrite your prompts and bio and tune your settings. Profile results guaranteed.",
        "eyebrow": "Dating profile optimization",
        "h1": "Dating profile optimization for men",
        "lede": "Your profile decides everything that comes after it. We rebuild it: photos picked and ordered, prompts and bio rewritten, settings tuned. Then you run it yourself, or we run it for you.",
        "service": "Dating profile optimization",
        "sections": [
            ("What a profile rebuild includes",
             "<ul><li><b>Photo selection and order:</b> a clear solo headshot first, then a full body shot, a hobby, a social photo, a candid and a conversation starter.</li>"
             "<li><b>Prompts and bio:</b> short, specific answers that are easy to reply to and clear about what you want.</li>"
             "<li><b>App settings:</b> preferences and features set up properly on each app.</li>"
             "<li><b>Feedback on what to shoot:</b> if you are missing a photo type, we tell you exactly what to take.</li></ul>"),
            ("Why the profile comes first",
             "<p>Paying for a subscription, swiping more or writing better openers all multiply what your profile already does. If the profile does not turn views into matches, more effort only speeds up the silence. Fix the profile first and everything else starts working harder.</p>"),
            ("The guarantee",
             f"<p><b>{GUARANTEE[0].upper() + GUARANTEE[1:]}.</b> This is the one guarantee we make, because the profile is the part we control. Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
            ("Guides if you want to do it yourself",
             "<p>Start with <a href=\"/dating-profile-pictures-for-men/\">dating profile pictures for men</a>, <a href=\"/best-hinge-prompts-for-guys/\">the best Hinge prompts for guys</a> and <a href=\"/dating-app-bio-for-men/\">the dating app bio formula</a>.</p>"),
        ],
        "faqs": [
            ("What is dating profile optimization?", "It is a rebuild of your dating profile: choosing and ordering photos, rewriting prompts and the bio, and tuning app settings so more of the right people match with you."),
            ("How many photos should a man's dating profile have?", "Six: a clear solo headshot first, a full body shot, a hobby photo, a social photo, a candid and a conversation starter."),
            ("Is there a guarantee on the profile rebuild?", f"Yes. Emerald Dating guarantees {GUARANTEE}."),
            ("Can I get a profile rebuild without full management?", "Yes. You can have Emerald Dating rebuild the profile and then run it yourself, or add full dating app management."),
        ],
    },
    {
        "slug": "about",
        "nav": "About",
        "title": "About Emerald Dating and David, the Founder",
        "desc": "Emerald Dating is a US-based dating app management service for busy men, founded by David, who has helped men with dating for over 10 years.",
        "eyebrow": "About",
        "h1": "About Emerald Dating",
        "lede": "Emerald Dating is a premium, fully personalized dating app management service for busy professional men, run by a US-based team and led by David, the founder.",
        "service": None,
        "sections": [
            ("What Emerald Dating is",
             "<p>We run dating apps for men who would rather be on dates than on apps. We rebuild the profile, swipe, message in the client's voice and coordinate the dates he approves, on Hinge, Bumble and Tinder. We are a dating app management service. We are not a matchmaking agency, and we never pay or recruit anyone to go on dates.</p>"),
            ("About David",
             "<p>David has helped men with dating for over 10 years. It started with helping friends, and it turned into a career. He holds a master's degree in psychology and has more than 50 client reviews on his <a href=\"https://www.upwork.com/freelancers/daveangel\" rel=\"noopener\">Upwork profile</a>, where he has worked as a dating assistant for years.</p>"
             "<p>He answers his own phone. Text or call (407) 718-9695.</p>"),
            ("What we believe",
             "<ul><li><b>Swiping is monotonous.</b> Your time is better spent on the date.</li>"
             "<li><b>The team is US based.</b> No overseas outsourcing and no bots.</li>"
             "<li><b>Privacy comes first.</b> Your apps, matches and conversations stay private.</li>"
             "<li><b>Respect goes both ways.</b> We are always respectful to the women our clients match with, and we expect the same from our clients.</li></ul>"),
            ("Quick facts",
             "<ul><li>Service: dating app management and dating profile optimization for men</li>"
             "<li>Apps: Hinge, Bumble and Tinder</li>"
             "<li>Clients: busy professional men in the US and Canada</li>"
             "<li>Team: US based, led by David, the founder</li>"
             f"<li>Guarantee: {GUARANTEE}</li>"
             "<li>Pricing: custom, quoted by David</li>"
             "<li>Contact: text or call (407) 718-9695, or apply at <a href=\"https://emerald.dating/apply\">emerald.dating/apply</a></li></ul>"),
        ],
        "faqs": [
            ("What is Emerald Dating?", "Emerald Dating is a US-based dating app management service for busy professional men. Its team rebuilds the client's profile, runs Hinge, Bumble and Tinder in his voice and coordinates dates he approves."),
            ("Who founded Emerald Dating?", "David, who has helped men with dating for over 10 years and holds a master's degree in psychology."),
            ("Is Emerald Dating a matchmaking service?", "No. Emerald Dating is a dating app management service. It works inside the apps clients already use and never pays or recruits anyone to go on dates."),
            ("How do I contact Emerald Dating?", "Text or call David at (407) 718-9695, or apply at emerald.dating/apply."),
        ],
    },
]
