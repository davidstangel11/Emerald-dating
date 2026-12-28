"""Service and about pages for the Emerald Dating site (rendered by build.py).

Each page: slug, nav (short link text), title, desc, eyebrow, h1, lede, service (schema serviceType or None),
sections [(h2, html)], faqs [(question, answer)].
House style: no em dashes, en dashes or double hyphens. No public prices. The only guarantee is the profile results guarantee.
Positioning: we help with the repetitive part of dating apps (profile, selective swiping, screening, a first hello, coaching).
The client takes over his own conversations early and plans his own dates. Never say we run whole conversations, book or plan dates,
or take over anyone's dating life.
"""

GUARANTEE = "16+ new quality matches in your first 7 days after we rebuild your profile, or your money back"

HANDOFF = ("<p>We do not carry on your conversations and we do not plan your dates. After a simple, respectful first hello, "
           "the conversation is yours. Chemistry is personal, and it should be built by the two people who might end up sharing a table.</p>")

PAGES = [
    {
        "slug": "dating-app-management",
        "nav": "Dating app management",
        "title": "Dating App Management for Men, Done With You | Emerald Dating",
        "desc": "Dating app help for busy men: profile optimization, selective swiping, compatibility screening and a thoughtful first hello. You take the conversation from there.",
        "eyebrow": "Dating app management",
        "h1": "Dating app management, done with you",
        "lede": "Emerald Dating takes the repetitive part of dating apps off your plate: the profile, the swiping, the screening and the first hello. You step in early, have the conversations yourself and meet people in person. Less time on your phone, more time with someone across the table.",
        "service": "Dating app management",
        "sections": [
            ("What we mean by dating app management",
             "<p>Meeting someone online involves two very different kinds of work. One is personal: talking, getting curious about another person, deciding whether you want to meet. The other is repetitive: sorting photos, rewriting prompts, scrolling through hundreds of profiles to find the few that fit.</p>"
             "<p>We help with the second kind so you have more time and energy for the first. It is sometimes called a dating assistant or dating profile management. It is not matchmaking, and it is not someone else living your dating life for you.</p>"),
            ("What we help with",
             "<ol><li><b>Personalized profile optimization.</b> We learn who you are and build a profile that represents you accurately and well.</li>"
             "<li><b>Thoughtful photo selection and presentation.</b> Your real photos, chosen and ordered with care, with clear advice on anything worth retaking.</li>"
             "<li><b>An authentic bio and prompts.</b> Written from a real conversation with you, so the words sound like you.</li>"
             "<li><b>Selective swiping.</b> Based on the preferences you give us, not on volume.</li>"
             "<li><b>Compatibility screening.</b> We look past the first photo for the things you told us matter.</li>"
             "<li><b>A simple, respectful first hello.</b> We help with a thoughtful introduction, then step back.</li>"
             "<li><b>Personal strategy and coaching.</b> Guidance on the apps, on conversations and on first dates whenever you want it.</li>"
             "<li><b>Ongoing feedback.</b> We review what is working and keep improving your profile and approach.</li></ol>"),
            ("Where you take over",
             "<p>Early. Most of our clients enjoy talking with and getting to know the people they match with. They simply appreciate help with the time-consuming part of finding someone compatible.</p>" + HANDOFF),
            ("Who it is for",
             "<p>Busy professional men in the US and Canada who would like to meet someone and do not have an hour a day to spend scrolling. How well a person handles a dating app says very little about what kind of partner he would be. Our work is for the men that gap leaves behind.</p>"),
            ("Who you work with",
             "<p>A small, US-based team led by David, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots. Your information stays private.</p>"),
            ("Guarantee and pricing",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> If your profile already performs well and you mainly want your time back, there is nothing to fix, so the guarantee is not needed and we tell you that before you start. Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"
             "<p>Pricing is custom because no two clients get the same plan. See <a href=\"/pricing/\">how pricing works</a>, or text David for a quote.</p>"),
        ],
        "faqs": [
            ("What is dating app management?", "At Emerald Dating it means help with the repetitive part of online dating: profile optimization, photo selection, bio and prompts, selective swiping, compatibility screening and a thoughtful first hello. The client takes over his own conversations early and plans his own dates."),
            ("Does Emerald Dating message my matches for me?", "Only at the very start. Emerald Dating helps with a simple, respectful introduction, and then the client takes over the conversation himself. It does not manage entire conversations."),
            ("Does Emerald Dating plan or book my dates?", "No. Clients talk with their matches and make their own plans. Emerald Dating offers coaching and first date advice whenever a client wants it."),
            ("Is dating app management the same as matchmaking?", "No. A matchmaker introduces you to people from a private database. Emerald Dating works with the apps you already use, such as Hinge, Bumble and Tinder."),
            ("Who works with me at Emerald Dating?", "A small, US-based team led by David, the founder, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots."),
            ("Does Emerald Dating have a guarantee?", f"Yes, a profile results guarantee: {GUARANTEE}. It applies when Emerald Dating rebuilds your profile."),
            ("How much does Emerald Dating cost?", "Pricing is custom. Your plan is built around your goals, your city, your schedule and the help you want. Text David at (407) 718-9695 for a quote."),
        ],
    },
    {
        "slug": "hinge-management",
        "nav": "Hinge management",
        "title": "Hinge Profile Help for Men | Emerald Dating",
        "desc": "Hinge help for busy men: photos and prompts that sound like you, selective likes, compatibility screening and a thoughtful first comment. You take the conversation from there.",
        "eyebrow": "Hinge management",
        "h1": "Hinge help that leaves the conversation to you",
        "lede": "Hinge rewards care: good photos, specific prompts and a thoughtful comment with a like. That care takes time many busy men do not have. We help with it, then hand the conversation to you.",
        "service": "Hinge profile management",
        "sections": [
            ("Why Hinge takes real work",
             "<p>Hinge is built around your profile. Every profile needs six photos and three written prompts, and likes land best when they come with a comment on something specific. A like with no comment is easy to ignore.</p>"
             "<p>For most established men, Hinge is where the right women are. It is also the app where a rushed profile is passed over fastest.</p>"),
            ("What we help with on Hinge",
             "<ul><li><b>Photos:</b> we choose and order your six, starting with a clear solo shot of your face.</li>"
             "<li><b>Prompts:</b> we pick three prompts that work as a set and write answers with you that sound like you and are easy to reply to.</li>"
             "<li><b>Selective likes:</b> sent to women who fit the preferences you gave us, not to everyone.</li>"
             "<li><b>Compatibility screening:</b> we read the whole profile for the things you told us matter.</li>"
             "<li><b>A thoughtful first comment:</b> short, specific and respectful.</li>"
             "<li><b>Coaching:</b> advice on conversations and first dates whenever you want it.</li></ul>"),
            ("Where you take over",
             "<p>As soon as there is someone worth talking to.</p>" + HANDOFF),
            ("Guides if you want to do it yourself",
             "<p>We publish everything we know. Start with <a href=\"/best-hinge-prompts-for-guys/\">the best Hinge prompts for guys</a>, <a href=\"/hinge-opening-lines/\">Hinge opening lines</a>, <a href=\"/hinge-face-check/\">how to pass Hinge Face Check</a> and <a href=\"/is-hinge-plus-worth-it/\">whether Hinge+ is worth it</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone help me with my Hinge profile?", "Yes. Emerald Dating helps with Hinge photos and prompts, sends selective likes based on your preferences, screens for compatibility and helps with a thoughtful first comment. You take over the conversation early."),
            ("What does Hinge help from Emerald Dating include?", "Photo selection and ordering, prompt writing, selective likes, compatibility screening, help with a first comment, coaching and ongoing feedback, from a US-based team."),
            ("Will someone else be talking to my Hinge matches?", "No. After a simple first hello, you have the conversation yourself. Emerald Dating does not manage entire conversations or plan dates."),
            ("Is Hinge good for men over 30?", "Yes. Hinge's prompt and comment format rewards men who can show some personality, and it is usually the best starting app for established men."),
            ("How fast will my Hinge results improve?", f"Emerald Dating's profile results guarantee is {GUARANTEE}. Individual results vary."),
        ],
    },
    {
        "slug": "tinder-management",
        "nav": "Tinder management",
        "title": "Tinder Profile Help for Men | Emerald Dating",
        "desc": "Tinder help for busy men: stronger photos, a clear bio, selective swiping for your preferences and a thoughtful first message. You take the conversation from there.",
        "eyebrow": "Tinder management",
        "h1": "Tinder help that leaves the conversation to you",
        "lede": "Tinder still has the biggest pool of any dating app. Finding the right people in it takes strong photos and a lot of patient sorting. We help with both, then hand the conversation to you.",
        "service": "Tinder profile management",
        "sections": [
            ("Why Tinder is hard for men",
             "<p>Tinder is photo first and crowded. A weak first photo means most women never read the rest of your profile. Swiping right on everyone does not help either, because it tells the app nothing useful about who you want to meet.</p>"),
            ("What we help with on Tinder",
             "<ul><li><b>Photos:</b> we choose a lead photo and a set that shows your face and your life as they are.</li>"
             "<li><b>Bio:</b> a short, specific bio that says what you want, in your words.</li>"
             "<li><b>Selective swiping:</b> for the preferences you gave us, not for volume.</li>"
             "<li><b>Compatibility screening:</b> we look past the first photo for what matters to you.</li>"
             "<li><b>A thoughtful first message:</b> one that references her profile and is easy to answer.</li>"
             "<li><b>Coaching:</b> advice on conversations and first dates whenever you want it.</li></ul>"),
            ("Where you take over",
             "<p>As soon as there is someone worth talking to.</p>" + HANDOFF),
            ("Guides if you want to do it yourself",
             "<p>Read <a href=\"/how-to-get-more-matches-on-tinder/\">how to get more matches on Tinder</a>, <a href=\"/dating-profile-pictures-for-men/\">the six dating profile pictures every man needs</a>, <a href=\"/dating-app-bio-for-men/\">the dating app bio formula</a> and <a href=\"/hinge-vs-tinder-for-men/\">Hinge vs Tinder for men</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone help me with Tinder?", "Yes. Emerald Dating helps with your Tinder photos and bio, swipes selectively for your preferences, screens for compatibility and helps with a thoughtful first message. You take over the conversation early."),
            ("Why am I not getting matches on Tinder?", "Usually the first photo and the profile, not the amount of swiping. Tinder is photo first, so a weak lead photo means the rest of the profile is never seen."),
            ("Does swiping right on everyone get more Tinder matches?", "No. It tells the app nothing useful about who you want to meet and fills your matches with people who are a poor fit."),
            ("Is Tinder worth it for men who want a relationship?", "It can be. Tinder has the largest pool and plenty of people on it want relationships, but it takes more sorting than Hinge."),
        ],
    },
    {
        "slug": "bumble-management",
        "nav": "Bumble management",
        "title": "Bumble Profile Help for Men | Emerald Dating",
        "desc": "Bumble help for busy men: a profile that sounds like you, selective swiping, compatibility screening and one thoughtful opener. You take the conversation from there.",
        "eyebrow": "Bumble management",
        "h1": "Bumble help that leaves the conversation to you",
        "lede": "Bumble changed its rules: men can now send the first message, but you get one opener until she replies. One message has to count. We help you make it a good one, and the conversation after it is yours.",
        "service": "Bumble profile management",
        "sections": [
            ("What changed on Bumble",
             "<p>Bumble ended its women message first rule in 2026. Either person can start the chat, a man gets one opener until she replies, and the reply window is 72 hours. That is good news for men who write with care and bad news for men who send \"hey\".</p>"),
            ("What we help with on Bumble",
             "<ul><li><b>Profile:</b> photos, bio and prompts rebuilt with you so she has something real to respond to.</li>"
             "<li><b>Selective swiping:</b> for the preferences you gave us.</li>"
             "<li><b>Compatibility screening:</b> we read the whole profile for what matters to you.</li>"
             "<li><b>The opener:</b> one simple, specific, respectful message built on a detail from her profile.</li>"
             "<li><b>Coaching:</b> advice on conversations and first dates whenever you want it.</li></ul>"),
            ("Where you take over",
             "<p>When she replies.</p>" + HANDOFF),
            ("Guides if you want to do it yourself",
             "<p>Read <a href=\"/bumble-men-message-first/\">how to write the Bumble opener</a>, <a href=\"/bumble-handles/\">how to use Bumble Handles</a>, <a href=\"/bumble-bee-ai-matchmaker/\">what Bumble Bee AI means for men</a> and <a href=\"/hinge-vs-bumble-for-men/\">Hinge vs Bumble for men</a>.</p>"),
            ("Guarantee",
             f"<p><b>Profile results guaranteed: {GUARANTEE}.</b> Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
        ],
        "faqs": [
            ("Can someone help me with my Bumble profile?", "Yes. Emerald Dating rebuilds your Bumble profile with you, swipes selectively for your preferences, screens for compatibility and helps with a thoughtful opener. You take over the conversation when she replies."),
            ("Can men message first on Bumble?", "Yes. Since 2026 men can send the first message on Bumble, with one opener until she replies and a 72 hour reply window."),
            ("What should a man's Bumble opener say?", "Reference one specific detail from her photos or prompts, keep it short and end with an easy question."),
            ("Is Bumble still worth using for men?", "As a second app, yes. Use it alongside Hinge and judge it on the quality of the conversations it leads to."),
        ],
    },
    {
        "slug": "dating-profile-optimization",
        "nav": "Profile optimization",
        "title": "Dating Profile Optimization for Men | Emerald Dating",
        "desc": "Personalized dating profile optimization for men: thoughtful photo selection, an authentic bio and prompts, and settings tuned. Profile results guaranteed.",
        "eyebrow": "Dating profile optimization",
        "h1": "Dating profile optimization for men",
        "lede": "A good profile is an accurate one. We help yours show who you are: photos chosen and ordered with care, a bio and prompts that sound like you, and settings tuned. Then you use it yourself, or we keep helping with the swiping and screening.",
        "service": "Dating profile optimization",
        "sections": [
            ("What a profile rebuild includes",
             "<ul><li><b>Photo selection and presentation:</b> a clear solo headshot first, then a full body shot, a hobby, a social photo, a candid and a conversation starter.</li>"
             "<li><b>An authentic bio and prompts:</b> short, specific answers written from a conversation with you, clear about what you want.</li>"
             "<li><b>App settings:</b> preferences and features set up properly on each app.</li>"
             "<li><b>Feedback on what to shoot:</b> if you are missing a photo type, we tell you exactly what to take.</li></ul>"),
            ("Why the profile comes first",
             "<p>Plenty of thoughtful, interesting men have profiles that hide it. Paying for a subscription or swiping more only multiplies what the profile already does. Get the profile right first, and the time you do spend on the apps starts to count.</p>"),
            ("The guarantee",
             f"<p><b>{GUARANTEE[0].upper() + GUARANTEE[1:]}.</b> This is the one guarantee we make, because the profile is the part we control. Conditions apply, see our <a href=\"https://emerald.dating/terms\">Terms</a>. Individual results vary.</p>"),
            ("Guides if you want to do it yourself",
             "<p>Start with <a href=\"/dating-profile-pictures-for-men/\">dating profile pictures for men</a>, <a href=\"/best-hinge-prompts-for-guys/\">the best Hinge prompts for guys</a> and <a href=\"/dating-app-bio-for-men/\">the dating app bio formula</a>.</p>"),
        ],
        "faqs": [
            ("What is dating profile optimization?", "It is a rebuild of your dating profile: choosing and ordering your real photos, writing an authentic bio and prompts, and tuning app settings so more of the right people notice you."),
            ("How many photos should a man's dating profile have?", "Six: a clear solo headshot first, a full body shot, a hobby photo, a social photo, a candid and a conversation starter."),
            ("Is there a guarantee on the profile rebuild?", f"Yes. Emerald Dating guarantees {GUARANTEE}."),
            ("Can I get a profile rebuild on its own?", "Yes. You can have Emerald Dating rebuild the profile and then use it yourself, or add ongoing help with selective swiping, compatibility screening, introductions and coaching."),
        ],
    },
    {
        "slug": "about",
        "nav": "About",
        "title": "About Emerald Dating and David, the Founder",
        "desc": "Emerald Dating helps busy men spend less time on dating apps and more time meeting people in person. Founded by David, who has helped men with dating for over 10 years.",
        "eyebrow": "About",
        "h1": "About Emerald Dating",
        "lede": "Emerald Dating exists to help people spend less time on their phones and more time with one another. We help busy men with the repetitive part of dating apps so they can put their energy into real conversations and real dates.",
        "service": None,
        "sections": [
            ("What Emerald Dating is",
             "<p>We help with the part of online dating that eats time: building an accurate, well presented profile, swiping selectively, screening for compatibility and writing a thoughtful first hello. Our clients take over their conversations early and build their own connections, on Hinge, Bumble and Tinder.</p>"
             "<p>We are not a matchmaking agency, we never pay or recruit anyone to go on dates, and we do not manage entire conversations or plan dates on a client's behalf.</p>"),
            ("Why we do this",
             "<p>Technology has given us a remarkable chance to meet people we would never otherwise have crossed paths with. The process of getting there, though, can be slow and monotonous, and it can wear down good people who would make wonderful partners.</p>"
             "<p>David believes that someone's ability to work a dating app says very little about his ability to love someone well. Everyone deserves the chance at real companionship, whatever his schedule and however naturally online dating comes to him. The hope behind Emerald Dating is to make meeting someone a little easier, a little less overwhelming and a little more personal.</p>"),
            ("About David",
             "<p>David has helped men with dating for over 10 years. It started with helping friends, and it turned into a career. He holds a master's degree in psychology and has more than 50 client reviews on his <a href=\"https://www.upwork.com/freelancers/daveangel\" rel=\"noopener\">Upwork profile</a>, where he has worked as a dating assistant for years.</p>"
             "<p>He answers his own phone. Text or call (407) 718-9695.</p>"),
            ("How the service has changed",
             "<p>In earlier years David's work often included handling conversations for clients, and some older reviews describe that. He has moved away from it. People should express themselves in their own words and find their own chemistry, so today the help ends at the first hello.</p>"),
            ("What we believe",
             "<ul><li><b>Less screen time, more real time.</b> The goal is fewer hours looking at a phone and more looking at another person.</li>"
             "<li><b>Your words, your connection.</b> We help you get to the conversation. You have it.</li>"
             "<li><b>Respect for everyone involved.</b> Our clients, the women they meet and the platforms that make the introductions possible.</li>"
             "<li><b>Clarity about what we do.</b> We describe our help plainly, here and on every call.</li>"
             "<li><b>The team is US based.</b> No overseas outsourcing and no bots.</li>"
             "<li><b>Privacy comes first.</b> Your information stays private.</li></ul>"),
            ("Quick facts",
             "<ul><li>Service: dating profile optimization, selective swiping, compatibility screening, help with introductions, and dating strategy and coaching for men</li>"
             "<li>Apps: Hinge, Bumble and Tinder</li>"
             "<li>Clients: busy professional men in the US and Canada</li>"
             "<li>Conversations and dates: handled by the client himself</li>"
             "<li>Team: US based, led by David, the founder</li>"
             f"<li>Guarantee: {GUARANTEE}</li>"
             "<li>Pricing: custom, quoted by David</li>"
             "<li>Contact: text or call (407) 718-9695, or apply at <a href=\"https://emerald.dating/apply\">emerald.dating/apply</a></li></ul>"),
        ],
        "faqs": [
            ("What is Emerald Dating?", "Emerald Dating is a US-based service that helps busy professional men with the repetitive part of dating apps: profile optimization, selective swiping, compatibility screening, a thoughtful first hello and coaching. Clients take over their own conversations early and plan their own dates."),
            ("Who founded Emerald Dating?", "David, who has helped men with dating for over 10 years and holds a master's degree in psychology."),
            ("Does Emerald Dating run conversations or plan dates for clients?", "No. Emerald Dating helps with a simple, respectful introduction, and the client takes over from there. It does not manage entire conversations or plan dates."),
            ("Is Emerald Dating a matchmaking service?", "No. Emerald Dating works with the apps clients already use and never pays or recruits anyone to go on dates."),
            ("How do I contact Emerald Dating?", "Text or call David at (407) 718-9695, or apply at emerald.dating/apply."),
        ],
    },
]
