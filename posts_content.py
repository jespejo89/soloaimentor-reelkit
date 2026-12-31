"""Content for the first 9 @soloaimentor carousels. Text in *stars* is highlighted lime."""

CTA = {"type": "cta"}

POSTS = [
    {"slug": "01_start_here", "slides": [
        {"type": "cover", "tag": "START HERE", "hook": "AI systems for *one-person businesses*"},
        {"type": "point", "head": "Who this is for", "body": "You run a business or side business mostly alone. You wear every hat. You want AI to take some of them off your head."},
        {"type": "list", "head": "What you'll get here", "items": ["Real AI systems, not random prompts", "Setups you can copy in under an hour", "Tools you can start for free"]},
        {"type": "list", "head": "What we cover", "items": ["Content and marketing", "Research and product ideas", "Admin on autopilot", "Planning your week", "Spending less on AI"]},
        {"type": "point", "head": "The rule", "body": "Every system posted here is one we actually use to run this page. If it doesn't save time, it doesn't get posted."},
        CTA]},
    {"slug": "02_ask_for_a_week", "slides": [
        {"type": "cover", "tag": "CONTENT", "hook": "Stop asking AI for a post. *Ask it for a week.*"},
        {"type": "point", "head": "One post at a time is slow", "body": "7 separate asks means 7 decisions, 7 restarts and 7 slightly different voices."},
        {"type": "point", "head": "AI forgets you every chat", "body": "Unless you give it a home base that already knows your business."},
        {"type": "list", "head": "The home base holds 3 things", "items": ["Who you help", "How you sound", "What you sell"]},
        {"type": "prompt", "head": "Then ask for the whole week", "prompt": "Plan 7 posts on [topic]: 2 that teach, 2 that prove, 2 that relate and 1 that sells. Write each with a hook and caption."},
        {"type": "point", "head": "You edit. You don't start from zero.", "body": "Same AI. Far better output. About 15 minutes for a week of drafts."},
        CTA]},
    {"slug": "03_tool_stack", "slides": [
        {"type": "cover", "tag": "TOOLS", "hook": "The *4-tool stack* behind a 1-hour content week"},
        {"type": "point", "head": "1. The brain", "body": "An AI chat with a Project space, like Claude or ChatGPT. It drafts the whole week."},
        {"type": "point", "head": "2. The design", "body": "Canva. Make one carousel template and reuse it every week."},
        {"type": "point", "head": "3. The scheduler", "body": "Buffer. Queue all 7 posts in one sitting and they go out daily."},
        {"type": "point", "head": "4. The inbox", "body": "ManyChat plus an email tool like MailerLite. Freebies go out while you sleep."},
        {"type": "point", "head": "Cost to start: $0", "body": "All four have free plans. The real cost is 1 hour a week, batched."},
        CTA]},
    {"slug": "04_spend_less_on_ai", "slides": [
        {"type": "cover", "tag": "SPEND LESS ON AI", "hook": "Stop using your *smartest AI* for every task"},
        {"type": "point", "head": "The problem", "body": "Top AI models are slower and burn through your plan limits fastest. Most tasks don't need them."},
        {"type": "point", "head": "1. Pick a manager", "body": "Your best AI plans the work and checks the result. That's where its brain pays off."},
        {"type": "point", "head": "2. Hire cheap workers", "body": "A cheaper or free AI writes first drafts: captions, outlines, summaries, rewrites."},
        {"type": "prompt", "head": "3. The manager reviews", "prompt": "Check this draft against my brief. Fix only what's wrong and tell me what you changed."},
        {"type": "point", "head": "The result", "body": "The same quality at the end, and your premium limits last much longer."},
        CTA]},
    {"slug": "05_check_demand", "slides": [
        {"type": "cover", "tag": "RESEARCH", "hook": "Check demand *before* you build anything"},
        {"type": "point", "head": "1. Look at what's new and selling", "body": "Find products in your market released in the last 3 months that already sell."},
        {"type": "point", "head": "2. Count real competitors", "body": "One seller can be luck. Two or more recent sellers on the same keyword means real demand."},
        {"type": "prompt", "head": "3. Mine the bad reviews", "prompt": "Here are 1 to 3 star reviews of a top product. List the top complaints and what buyers wish existed."},
        {"type": "prompt", "head": "4. Find your angle", "prompt": "From these complaints, give me 5 product angles that fix them. Rank them by how easy they are to make."},
        {"type": "point", "head": "5. Test it small", "body": "Post about the idea first. Saves and comments tell you if it's worth building."},
        CTA]},
    {"slug": "06_never_take_notes", "slides": [
        {"type": "cover", "tag": "ADMIN ON AUTOPILOT", "hook": "Never take notes on a call *again*"},
        {"type": "point", "head": "1. Record it", "body": "Use your meeting app's recording, or a voice memo on your phone."},
        {"type": "point", "head": "2. Get the transcript", "body": "Most meeting tools transcribe for you. Voice memos can be transcribed too."},
        {"type": "prompt", "head": "3. Turn it into action", "prompt": "From this transcript give me: a 5-line summary, every decision made, and a to-do list with owners and dates."},
        {"type": "point", "head": "4. File it", "body": "Save the summary with the client or project, so future you can find it in seconds."},
        {"type": "list", "head": "Works for", "items": ["Client and sales calls", "Course and training videos", "Voice notes on a walk", "Solo brainstorms"]},
        CTA]},
    {"slug": "07_weekly_review", "slides": [
        {"type": "cover", "tag": "PLANNING", "hook": "The *15-minute* weekly review for solo owners"},
        {"type": "point", "head": "Why bother", "body": "When you do everything, you rarely step back. 15 minutes a week keeps you on the right work."},
        {"type": "point", "head": "Step 1: Brain dump", "body": "List what you did, what slipped and what's on your mind. Messy is fine."},
        {"type": "prompt", "head": "Step 2: Paste this prompt", "prompt": "Act as my business coach. From my notes: what moved the business forward, what was busywork, and my top 3 priorities for next week. Be blunt."},
        {"type": "point", "head": "Step 3: Book the 3", "body": "Put the 3 priorities on your calendar before Monday. Everything else waits."},
        {"type": "point", "head": "Same time, every week", "body": "Friday afternoon or Sunday evening works for most people. Set a repeating reminder."},
        CTA]},
    {"slug": "08_five_prompts", "slides": [
        {"type": "cover", "tag": "QUICK WINS", "hook": "5 AI prompts every solo owner should *save*"},
        {"type": "prompt", "head": "1. The reply drafter", "prompt": "Draft a short, friendly reply to this email in my casual tone. End with one clear next step: [paste]"},
        {"type": "prompt", "head": "2. The simplifier", "prompt": "Rewrite this so a 12-year-old could understand it. Keep every fact: [paste]"},
        {"type": "prompt", "head": "3. The devil's advocate", "prompt": "Here's my plan. List the 5 biggest ways it could fail and how to prevent each one: [paste]"},
        {"type": "prompt", "head": "4. The repurposer", "prompt": "Turn this into 3 social posts, 1 email and 5 hook ideas: [paste]"},
        {"type": "prompt", "head": "5. The SOP maker", "prompt": "I'll describe how I do this task. Turn it into a checklist someone else could follow: [describe]"},
        CTA]},
    {"slug": "09_ai_remembers_you", "slides": [
        {"type": "cover", "tag": "SETUP", "hook": "Make AI *remember your business* in 10 minutes"},
        {"type": "point", "head": "The problem", "body": "Every new chat starts from zero, so you explain your business again and again."},
        {"type": "point", "head": "1. Create a Project", "body": "Claude and ChatGPT both have Projects: a workspace that keeps your files and instructions."},
        {"type": "list", "head": "2. Add 3 things", "items": ["Who you help", "How you sound (paste 3 of your best posts)", "What you sell, with prices"]},
        {"type": "prompt", "head": "3. Write the instructions", "prompt": "You work for my business. Always use the files in this Project, write in my voice, and ask before guessing."},
        {"type": "point", "head": "4. Work inside it", "body": "Every chat in that Project now starts already knowing your business."},
        CTA]},
]
