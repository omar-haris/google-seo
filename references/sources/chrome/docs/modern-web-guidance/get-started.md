<!-- source: https://developer.chrome.com/docs/modern-web-guidance/get-started -->
> Documentation index: https://developer.chrome.com/docs/llms.txt

Modern Web Guidance is a set of skills that embed web platform expertise, best practices, and browser compatibility data directly into your coding agents. It helps to steer your coding agents away from legacy patterns, and instead toward solutions that harness the power and capabilities of the modern web platform.

## Installation

Modern Web Guidance can be installed and used with any coding agent that supports skills.

### `modern-web-guidance` CLI (recommended)

The recommended installation method is through the `modern-web-guidance` CLI built by the Chrome team. Installing Modern Web Guidance through the `modern-web-guidance` CLI will enable automatic updates. You can install from the `modern-web-guidance` CLI like so:

```bash
npx modern-web-guidance@latest install
```

Optionally, if you're developing Chrome extensions, we recommend the following command:

```bash
npx modern-web-guidance@latest install --choose
```

This runs an interactive wizard to install the skills to your preferences.

If you'd prefer to install Modern Web Guidance without using the `modern-web-guidance` CLI, refer to the following agent-specific instructions. Just note that most of these options don't support automatic updates.

### Antigravity

[Download Antigravity](https://antigravity.google/download) and enable "modern-web-guidance" during the installation flow, or from your **Settings** page under **Customizations** then **Build with Google Plugins**.

### Antigravity CLI

```bash
agy plugin install https://github.com/GoogleChrome/modern-web-guidance
```

### Gemini CLI

```bash
gemini extensions install https://github.com/GoogleChrome/modern-web-guidance --auto-update
```

### JetBrains WebStorm

You can find Modern Web Guidance in the [Skill Manager](https://blog.jetbrains.com/ai/2026/04/skill-manager-and-skill-repository/), available under **Settings** \> **AI Assistant** \> **Skills** . Select a skill to open its details page. To install the skill, click the **Install** button to apply it to the current IDE instance.

> [!NOTE]
> **Note:** You can choose a different installation target, also available under the **Install** menu.

### GitHub CLI

```bash
gh skill install GoogleChrome/modern-web-guidance
```

### `npx skills`

```bash
npx skills add GoogleChrome/modern-web-guidance
```

### Claude Code

```bash
claude plugin marketplace add GoogleChrome/modern-web-guidance
claude plugin install modern-web-guidance@googlechrome
```

### Codex

```bash
codex plugin marketplace add GoogleChrome/modern-web-guidance
codex plugin add modern-web-guidance@googlechrome
```

### Copilot CLI

Installing Modern Web Guidance for use with Copilot takes two steps:

**1.** Add the marketplace:

    /plugin marketplace add GoogleChrome/modern-web-guidance

**2.** Install the plugin from the marketplace:

    /plugin install modern-web-guidance@googlechrome

### Goose

```bash
goose plugin install https://github.com/GoogleChrome/modern-web-guidance --auto-update
```

### Grok

```bash
grok plugin install https://github.com/GoogleChrome/modern-web-guidance --trust
```

### Kimi Code

```bash
/plugins install https://github.com/GoogleChrome/modern-web-guidance
```

### Qoder CLI

```bash
qoder plugin marketplace add GoogleChrome/modern-web-guidance
qoder plugin install modern-web-guidance@googlechrome
```

### Qwen Code

```bash
qwen plugin marketplace add GoogleChrome/modern-web-guidance
qwen plugin install modern-web-guidance@googlechrome
```

## Explore before installation

Evaluate the Modern Web Guidance guide library prior to installation by searching with a query or retrieving our guides by ID. To do this, use the CLI's `search` command to find the use case ID using a prompt:

```bash
npx modern-web-guidance@latest search "animate a dialog modal backdrop"
```

This will output a JSON object in your terminal:

```json
[{"id":"light-dismiss-a-dialog","description":"Create a modal dialog that can be closed via light dismiss (i.e. clicking or tapping outside of the dialog)","category":"ui-behaviors","featuresUsed":["<dialog closedby>"],"tokenCount":1085,"similarity":0.7076},
{"id":"animate-to-from-top-layer","description":"Animate elements such as dialogs, popovers, and tooltips as they're entering/exiting the top layer.","category":"ui-behaviors","featuresUsed":["::backdrop","<dialog>","overlay","Popover","@starting-style","transition-behavior"],"tokenCount":1541,"similarity":0.6842},
{"id":"declarative-dialog-popover-control","description":"Toggle the visibility of a dialog or popover from a button without writing JavaScript.","category":"ui-behaviors","featuresUsed":["Invoker commands","Popover","<dialog>"],"tokenCount":2684,"similarity":0.5685},
{"id":"html","description":"Action-oriented guidelines for modern HTML architecture, semantics, native interactive APIs (Dialog, Popover, Details), focus management, and resource prioritization. Use this guide when structuring web documents, implementing native overlays, or optimizing resource loading order.","category":"html","tokenCount":5484,"similarity":0.5471},
{"id":"accessibility","description":"Actionable coding guidelines for building accessible web applications, covering semantic HTML, focus management, forms, media, and testing. Use this skill when auditing or implementing accessibility features, keyboard navigation, or ARIA.","category":"accessibility","tokenCount":7129,"similarity":0.5102}]
```

By reading the `description` values, you can then choose the `id` that best reflects your goal, and use the `retrieve` command:

```bash
npx modern-web-guidance@latest retrieve "animate-to-from-top-layer"
```

In this case, the [guide Markdown for the `animate-to-from-top-layer` use case](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/guides/ui-behaviors/animate-to-from-top-layer/guide.md?plain=1) will display in the terminal. For other guides, replace `animate-to-from-top-layer` with [any valid guide ID](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).

## Pair with the Developer Knowledge MCP server

The [Developer Knowledge MCP server](https://developers.google.com/knowledge/mcp)
is a remote server that searches live, official Google developer
documentation, including `developer.chrome.com` and `web.dev`, so your agent
can ground its answers in current docs. It provides the `search_documents`,
`get_documents`, and `answer_query` tools and complements the
Modern Web Guidance skills:
Modern Web Guidance tells your agent *which*
modern pattern to use, and when the agent also needs the full, current
documentation for a feature---such as the exact syntax of a CSS property, a
built-in AI API, or a Baseline status---it can look it up directly with the
Developer Knowledge MCP server.

To add it to your agent, follow
[Configure your IDE or coding agent](https://developers.google.com/knowledge/mcp#configure-ide)
and select your client. To teach your agent when to search the docs, also
install the
[`retrieving-developer-knowledge`](https://developers.google.com/knowledge/mcp#agent-skill)
agent skill alongside Modern Web Guidance.

With both installed, you can combine them in a single prompt:

    Use Modern Web Guidance to build an accessible popover tooltip with CSS Anchor
    Positioning, and check the official Chrome docs for the current browser support
    and any fallback this project's Baseline target requires.

## Why use Modern Web Guidance?

Modern Web Guidance provides a benefit to the web developer over unassisted AI models for three distinct reasons:

1. AI coding agents tend to default to older, outdated solutions to modern web development problems. These solutions often contain JavaScript to provide functionality for problems that are better solved by modern CSS and HTML APIs.
2. AI models historically haven't been aware of---or have incorrect information about---the latest web platform features.
3. Finally, AI models tend to make outdated recommendations that don't take project requirements or browser support criteria into account---rather than tailoring guidance to the [Baseline](https://web.dev/baseline) requirements of a given project.

Modern Web Guidance addresses these shortcomings, and ensures that your AI-assisted coding workflow has the tools to adopt newer web platform features first---and with fallbacks in mind.

## What's in Modern Web Guidance?

Modern Web Guidance includes best practices for over 100 web development use cases across several core disciplines. Under the hood, it's an agent skill that instructs your coding agent how to call the [`modern-web-guidance`](https://npmx.dev/package/modern-web-guidance) CLI to find and retrieve the best guidance for your use case.

- **User experience:** View transitions, CSS `scrollbar-color` styling, and entry and exit animations.
- **CSS:** Container queries, modern color spaces such as `oklch`, CSS subgrid layout, `text-wrap`, and typography line-height trimming.
- **Performance:** Interaction to Next Paint (INP) diagnostics, `scheduler.yield` for breaking up long tasks, background task scheduling, and image loading prioritization.
- **Forms:** Auto-sizing input fields (`field-sizing: content`), and accurate validation styles with `:user-invalid`.
- **Built-in UI components:** Direct control over dialogs, CSS Anchor Positioning for tooltips, and `popover`.
- **Accessibility:** Accessible error announcements, and keyboard focus management.
- **Built-in AI:** Use local, on-device client models (native Language Detection, Summarization, and Translation APIs).
- **Passkeys:** Passkey registration, authentication, and management.

These are a few of the guides from each category. To see all guides, you can view the [full list of guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt).

## Baseline

[Baseline](https://web.dev/baseline) brings clarity to developers around which web features are interoperable in major browser engines. If a web feature is Baseline, you can trust the level of browser compatibility. Web features fall into one of three categories defined by Baseline:

- **Limited availability** means the feature is not interoperable.
- **Newly available** means the feature recently became interoperable within the last 30 months.
- **Widely available** means the feature has been interoperable for at least 30 months or more.

While Baseline is a definition for web feature interoperability, it's also a configurable aspect of your project. You can [choose a Baseline target](https://web.dev/articles/how-to-choose-your-baseline-target), then configure your project to use it by adding it to your `AGENTS.md` or `CLAUDE.md` file, for example:

    This project's Baseline target is Baseline 2024.

    <other project info...>

> [!IMPORTANT]
> **Important:** If you install Modern Web Guidance but don't configure a Baseline target for your project, Modern Web Guidance will default to Baseline Widely available.

### Modern Web Guidance and feature fallbacks

Modern Web Guidance uses a wide array of modern web features. Some of these might be Baseline Newly or Widely available, but some might be Limited availability. In cases where a feature isn't Widely available, use case guides provide agents with specific instructions on how to ensure broader compatibility in browsers that don't support the feature. In many cases, fallbacks are implemented as progressive enhancements where the modern feature is able to be used wherever it's supported. If polyfills are needed for unsupported browsers, agents are always instructed to load them conditionally so they only incur a cost where necessary.

## How is accuracy ensured?

Each use case in Modern Web Guidance contains a set of evals that are continuously calibrated to ensure quality output.

Use case evals run an automated QA harness to test for correct agent behavior, with [Playwright](https://playwright.dev/) playing a central role:

1. For each guide, a Playwright script is developed to test if the guide's implementation details were followed---for example, if `@media (prefers-reduced-motion: reduce)` was observed where it's a requirement.
2. These Playwright scripts continuously calibrate against a "correct" reference demo implementation that expects a 100% pass rate. On the other end, the scripts check against a deliberately flawed implementation that expects a 0% pass rate.
3. If either or both of the "correct" and deliberately flawed implementations fail to produce 100% and 0% pass rates, respectively, a generator automatically retries using context until 100% calibration is achieved.
4. Finally, end-to-end evaluations on a base application are applied. One of these evals is unguided, which is a control, using the default training data without invoking Modern Web Guidance to complete a task. Another eval (the experiment) addresses the same task using Modern Web Guidance.

Our evals run multiple times per week with state-of-the-art models and coding agents, giving us a clear picture of how well agents perform with and without our guidance. On average, early results show a 37 percentage point improvement in adherence to modern best practices when agents are equipped with Modern Web Guidance. However, your results may vary depending on your project requirements, model, the prompts you write, and your preferred agentic coding tools.

## Enable guidance for volatile features

Volatile features are experimental web features implemented in only one browser engine, and are subject to breaking changes. To enable guidance for these features the following command in your project root:

```bash
npx modern-web-guidance@latest set-allow-volatile-features
```

> [!CAUTION]
> **Caution:** Even though Modern Web Guidance guides include fallback strategies for unsupported browsers, volatile features have recently shipped in only one browser engine or are still stabilizing. Their APIs or behavior may change in future browser releases, which could require updating your implementation later.

## Enable guidance for features in origin trial

When experimental features first ship, they're usually hidden behind a flag, or made only available on production websites through [origin trials](https://developer.chrome.com/origintrials#/trials/active). Some Modern Web Guidance guides use these features, but the guidance for them is not made available to your coding agent by default. To get guidance for these features, run the following command in your project root:

```bash
npx modern-web-guidance@latest set-allow-origin-trials
```

## Next steps

Now you have a general overview of Modern Web Guidance, and the potential it has to make it easier to adopt modern web best practices in your AI coding workflow. You can now explore the [guides](https://developer.chrome.com/docs/modern-web-guidance/guides.md.txt) provided by Modern Web Guidance.