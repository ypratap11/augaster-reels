---
title: "Claude Can Now Save Your Logins: What Small Businesses Should Know"
date: "2026-12-28"
slug: "claude-saved-logins-beta"
description: "Anthropic has opened a beta of Saved Logins for Claude. The feature lets Claude sign in to websites for you, using a username and password you've stored, whe..."
tags: ["Claude", "Anthropic", "AI", "SmallBusiness", "Automation", "AITools"]
series: "Augaster AI Digest"
video: "https://www.instagram.com/reel/DhgU2DtzPET/"
---
**What happened.** Anthropic has opened a beta of Saved Logins for Claude. The feature lets Claude sign in to websites for you, using a username and password you've stored, whenever Claude uses its browser.

**How it works.** There are two permission modes. In the default 'Ask every time' mode, you approve each sign-in with a passkey, and the password is locked with a key that Anthropic does not hold. In 'Always allow' mode, Claude can sign in to that site without asking, though it may still ask in some cases, and Anthropic holds the key that decrypts the stored password. Scheduled tasks that use the cloud browser can use an 'Always allow' login. You approve it the first time a task needs it, and later runs usually don't ask. Password fields are hidden from Claude, but Claude may still see a password if the website shows it on the page. Anthropic says it does not use saved passwords to train its models. Saved passwords expire 90 days after you last saved them, whatever the permission mode. Expired passwords can't be used and are deleted from Anthropic's database, while sites and usernames don't expire automatically.

**Availability.** The beta is rolling out gradually on Pro, Max and Ultra plans in the US. It works on Claude on the web, on iPhone and on Mac, where there's a built-in browser. The Mac app needs macOS 15 or later. It doesn't work yet in the Android or Windows apps, and Claude in Chrome is listed as unsupported. Anthropic's help page says saved logins 'may not be available on all sites', and reporting from The Next Web says many banks can't be saved.

**What it means for small businesses.** If you already use Claude for browser tasks, this removes a lot of repeated sign-in friction, especially for recurring scheduled tasks. The catch is trust. Anthropic's own warning says that once a login is approved for a task, 'Claude can sign in and act as you on that site while you're away.' Anthropic's safety guidance says its measures lower the risk of prompt injection but don't remove it. Also note that deleting a saved login does not sign Claude out of sites. The cloud browser can stay signed in for up to seven days after it was last used.

**Our take.** Treat this as a feature to ease into. Start with low-risk scheduled tasks, as Anthropic advises, and don't schedule ones that make purchases, send messages or open sensitive files. Keep the default 'Ask every time' mode unless you have a clear reason to switch a site to 'Always allow'.

**Sources**
- Claude Help Center (Anthropic): https://support.claude.com/en/articles/19073289-save-logins-so-claude-can-sign-in-for-you
- The Next Web (Ana Maria Constantin), December 25, 2026 - 6:13 pm GMT: https://thenextweb.com/news/claude-saved-logins-passwords-sign-in-anthropic
- AI Weekly alert, December 26, 2026 at 09:31 UTC (updated December 27, 2026): https://aiweekly.co/alerts/anthropic-opens-claude-saved-logins-beta-to-us-paid-users
