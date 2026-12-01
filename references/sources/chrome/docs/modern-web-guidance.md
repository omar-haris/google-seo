<!-- source: https://developer.chrome.com/docs/modern-web-guidance -->
> Documentation index: https://developer.chrome.com/docs/llms.txt

[![](http://developer.chrome.com/static/docs/modern-web-guidance/image/mwg-animated-logo-noloop.gif)](http://developer.chrome.com/docs/modern-web-guidance/get-started.md.txt)

# Modern Web Guidance

<br />

Modern Web Guidance is a set of skills that embed web platform expertise, best practices, and browser compatibility data directly into your coding agents.

**Install with `modern-web-guidance` CLI (recommended):**

```bash
npx modern-web-guidance@latest install
```
[Get started](http://developer.chrome.com/docs/modern-web-guidance/get-started.md.txt) [Explore guides](http://developer.chrome.com/docs/modern-web-guidance/guides.md.txt) [View on GitHub](https://github.com/GoogleChrome/modern-web-guidance-src)

## Works with your preferred AI coding agent

Modern Web Guidance can be used with your favorite AI coding agents, ensuring you have access to guidance for modern web best practices in your preferred workflow. [View all installation options](http://developer.chrome.com/docs/modern-web-guidance/get-started.md.txt#installation)

### ![](https://developer.chrome.com/static/docs/modern-web-guidance/image/vercel.svg)`npx skills`

Install Modern Web Guidance in your project using Vercel's Agent Skills:

```text
npx skills add GoogleChrome/modern-web-guidance
```

### ![](https://developer.chrome.com/static/docs/devtools/agents/images/claude.svg)Claude Code

Install Modern Web Guidance skills for Claude Code:

```text
claude plugin marketplace add GoogleChrome/modern-web-guidance
claude plugin install modern-web-guidance@googlechrome
```

### ![](https://developer.chrome.com/static/docs/modern-web-guidance/image/copilot.svg)Copilot CLI

Install Modern Web Guidance skills for Copilot CLI:

```text
# 1. Add the marketplace:
/plugin marketplace add GoogleChrome/modern-web-guidance
# 2. Install the plugin
/plugin install modern-web-guidance@googlechrome
```

### ![](https://developer.chrome.com/static/docs/devtools/agents/images/antigravity.svg)Antigravity CLI

Install Modern Web Guidance skills for Antigravity CLI:

```text
agy plugin install https://github.com/GoogleChrome/modern-web-guidance
```
![Chrome DevTools](https://developer.chrome.com/static/docs/modern-web-guidance/image/devtools-logo.svg)

**Looking to explore more of Chrome's agent tooling?** Use [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents.md.txt) to let your coding agent inspect, debug, and verify your pages in a live Chrome browser.

## See Modern Web Guidance in action

Watch how Modern Web Guidance embeds web platform expertise into your coding agent---and pairs with Chrome DevTools for agents to close the build-and-verify loop. [Watch all videos](https://www.youtube.com/watch?v=mogYbZ4CFB8&list=PLKkLHHhafabo) [Video](https://www.youtube.com/watch?v=PsrHq5F_BAc)

### What is Modern Web Guidance?

Learn what Modern Web Guidance is, the problem it solves, and how it improves your AI-assisted web development workflow. [Video](https://www.youtube.com/watch?v=mogYbZ4CFB8)

### Agentic web development with Modern Web Guidance \& DevTools

See how Modern Web Guidance and Chrome DevTools for agents work together to steer coding agents toward modern web features upfront and verify changes in a live browser.

## What's new in Modern Web Guidance 1.0

Explore the 1.0 release, 200+ expert-vetted skills, our public evaluation benchmark, and deep dives into how Modern Web Guidance upgrades your agentic workflow. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-v1-announcement.png)](http://developer.chrome.com/blog/modern-web-guidance-v1.md.txt)

### [Modern Web Guidance 1.0: Web platform expertise for agents](http://developer.chrome.com/blog/modern-web-guidance-v1.md.txt)

Why we built Modern Web Guidance 1.0 with input from Mozilla and Microsoft to close your coding agent's web platform knowledge gap. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-guide-catalog.png)](http://developer.chrome.com/docs/modern-web-guidance/guides.md.txt)

### [Browse the catalog of 200+ expert-vetted guides](http://developer.chrome.com/docs/modern-web-guidance/guides.md.txt)

Explore distilled guides authored by Chrome subject-matter experts across CSS, Web UI, HTML, JavaScript, Core Web Vitals, accessibility, security, and Web AI. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-modernization.png)](http://developer.chrome.com/docs/modern-web-guidance/modernization-workflow.md.txt)

### [Modernize codebases with the refactor skill](http://developer.chrome.com/docs/modern-web-guidance/modernization-workflow.md.txt)

Run `npx modern-web-guidance@latest legacy-scan` to pair fast local syntax checks with contextual agent review and migrate legacy patterns. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-eval-dashboard.png)](https://googlechrome.github.io/modern-web-guidance-src/)

### [91% pass rate on the public evaluation dashboard](https://googlechrome.github.io/modern-web-guidance-src/)

Inspect real-world evaluation prompts, AST checks, and benchmark pass rates comparing unguided frontier models (\~51%) against Modern Web Guidance (91%). [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-top-10-ai-gaps.png)](http://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev.md.txt)

### [Top 10 things AI gets wrong in web development](http://developer.chrome.com/blog/top-10-things-ai-gets-wrong-in-web-dev.md.txt)

Explore 10 common tasks where unguided frontier models fail nearly half of modern web checks---from custom modals to layout thrashing---and how to fix them. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-baseline-fallbacks.png)](http://developer.chrome.com/blog/cross-browser-by-default.md.txt)

### [Cross-browser by default: How Baseline fallbacks work](http://developer.chrome.com/blog/cross-browser-by-default.md.txt)

Learn how live `web-features` Baseline data and your project's browser targets automatically generate progressive enhancement, `@supports` queries, or polyfills. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-vector-search.png)](http://developer.chrome.com/blog/mwg-technical-deep-dive.md.txt)

### [Local vector search: From 507 MB to a 7-line loop](http://developer.chrome.com/blog/mwg-technical-deep-dive.md.txt)

Go under the hood of Modern Web Guidance's lightweight local vector index, retrieving the exact guides your agent needs in milliseconds. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-continuous-learning.png)](http://developer.chrome.com/blog/beyond-code-generation.md.txt)

### [Beyond code generation: Continuous developer learning](http://developer.chrome.com/blog/beyond-code-generation.md.txt)

Turn your coding agent into an interactive learning partner that introduces and explains modern HTML, CSS, and Web API features while you build.

## Proven in production: Partner case studies

See how engineering teams at Policybazaar, MetaMask, WeTV, and note inc. use Modern Web Guidance and Chrome DevTools for agents in production. [![](http://developer.chrome.com/static/blog/policybazaar-agentic-audit/images/hero.png)](http://developer.chrome.com/blog/policybazaar-agentic-audit.md.txt)

### [Policybazaar \& Pensionbazaar: 92% less auditing effort](http://developer.chrome.com/blog/policybazaar-agentic-audit.md.txt)

Cut new page turnaround and UI bugs by over 90% and reduced manual Core Web Vitals auditing effort by 92% using Modern Web Guidance and DevTools for agents. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-metamask.png)](http://developer.chrome.com/blog/metamask-modern-web-guidance.md.txt)

### [MetaMask: Automated PR reviews for modern UI](http://developer.chrome.com/blog/metamask-modern-web-guidance.md.txt)

Deployed a three-line advisory PR review bot across \~480 pull requests, driving 43 accessibility and semantic HTML fixes with a 15-minute median turnaround. [![](http://developer.chrome.com/static/blog/wetv-agentic-performance-debugging/images/wetv-hero.png)](http://developer.chrome.com/blog/wetv-agentic-performance-debugging.md.txt)

### [WeTV: 87% faster performance debugging in CI/CD](http://developer.chrome.com/blog/wetv-agentic-performance-debugging.md.txt)

Added Chrome DevTools for agents and Modern Web Guidance to CI/CD to automatically diagnose and fix 90% of recurring CLS regressions. [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/card-note-inc.png)](http://developer.chrome.com/blog/mwg-with-internal-component.md.txt)

### [note inc.: 61% to 94% modern web guideline adherence](http://developer.chrome.com/blog/mwg-with-internal-component.md.txt)

Combined Modern Web Guidance with rules for its internal `note-ui` design system, lifting modern web adherence to 94% and LCP prioritization by 28%.

## Prompts for better user experiences

Try out a few of the following sample prompts to invoke Modern Web Guidance in your AI-assisted coding workflow to build new features, modernize legacy code, and speed up your app.

### Build new user experiences

```text
Create an accordion-style stats component that smoothly animates on open and close.
```

```text
Build a tab bar with a sliding highlight that tracks active items using CSS Anchor Positioning.
```

```text
Design a dashboard card that uses container queries to adapt its layout to its own width.
```

### Modernize legacy code

```text
Update legacy modal window implementations to use the <dialog> element and animate them using modern CSS features.
```

```text
Migrate legacy tooltips to use the Popover API and CSS Anchor Positioning.
```

### Improve security

```text
Implement a passkey-based login flow using the latest WebAuthn features.
```

```text
Implement a starter Content Security Policy (CSP) without breaking my app.
```

```text
Perform a security audit of my site and suggest improvements.
```

### Improve performance

```text
Set up my app to begin preloading pages when users hover over important links.
```

```text
My app has lots of long tasks, and its INP is affected. Help me fix it.
```

```text
Help me improve my app's LCP.
```
[![](http://developer.chrome.com/static/docs/modern-web-guidance/image/codelab-icon.png)](https://codelabs.developers.google.com/codelabs/modern-web-guidance-101)

### [Intro to Modern Web Guidance codelab](https://codelabs.developers.google.com/codelabs/modern-web-guidance-101)

Discover how to guide your AI coding assistants to produce cutting-edge, interoperable web code! In this introductory codelab, you will audit a legacy web app and use the Modern Web Guidance tool to prompt agents toward modern best practices. Learn to set Baseline browser targets, optimize Core Web Vitals, and transform generic AI outputs into high-performance web solutions. [Get started](https://codelabs.developers.google.com/codelabs/modern-web-guidance-101) [![](http://developer.chrome.com/static/docs/modern-web-guidance/image/dtfa-hero.png)](http://developer.chrome.com/docs/devtools/agents.md.txt)

### [Use Modern Web Guidance skills with Chrome DevTools for agents](http://developer.chrome.com/docs/devtools/agents.md.txt)

Combine [Chrome DevTools for agents](https://developer.chrome.com/docs/devtools/agents.md.txt) with Modern Web Guidance skills to close the build-and-verify loop. Run real-time Lighthouse audits, emulate user flows, analyze memory leaks, and debug live browser sessions, Chrome extensions, or WebMCP tools via MCP or the CLI---then automatically apply modern web fixes. [Explore Chrome DevTools for agents](http://developer.chrome.com/docs/devtools/agents.md.txt) [![](http://developer.chrome.com/static/blog/devtools-for-agents-3p-tools/img/CD4A-3p-tools-thumbnail.png)](http://developer.chrome.com/blog/devtools-for-agents-3p-tools.md.txt)

### [Unlock runtime insights with third-party developer tools](http://developer.chrome.com/blog/devtools-for-agents-3p-tools.md.txt)

Learn how frameworks and libraries can expose rich runtime state directly to AI coding assistants in Chrome DevTools for agents. [![](http://developer.chrome.com/static/blog/agent-ready-toolkit/img/thumbnail-agent-ready-toolkit.png)](http://developer.chrome.com/blog/agent-ready-toolkit.md.txt)

### [A developer toolkit to make your website agent-ready](http://developer.chrome.com/blog/agent-ready-toolkit.md.txt)

Audit and test how AI agents interact with your pages using the Lighthouse Agentic browsing category and Chrome DevTools for agents. [![](http://developer.chrome.com/static/blog/google-chat-memory-leaks-devtools-for-agents/images/hero.png)](http://developer.chrome.com/blog/google-chat-memory-leaks-devtools-for-agents.md.txt)

### [Google Chat: 30+ memory leaks fixed with DevTools for agents](http://developer.chrome.com/blog/google-chat-memory-leaks-devtools-for-agents.md.txt)

See how the Google Chat engineering team automated heap snapshot analysis with Chrome DevTools for agents to fix over 30 memory leaks.

## Learn how to contribute

Have ideas on how to improve Modern Web Guidance? Learn how you can contribute! [Learn more](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/CONTRIBUTING.md)