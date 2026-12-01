<!-- source: https://developer.chrome.com/docs/modern-web-guidance/guides/accessibility/accessible-generated-content -->
<br />

Web features: [Content](https://webstatus.dev/features/content) [Alt text for generated content](https://webstatus.dev/features/alt-text-generated-content)

> [!NOTE]
> **Note:** These guides are authored for AI coding agents (apologies for the robotic tone!). To have your coding agent adopt these patterns automatically, check out [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance).

- **DON'T** use `content` to convey meaningful text (labels, state, instructions) --- keep that in the DOM (WCAG F87). The alt text argument is harm reduction for cases where decoration accidentally carries meaning, not a license.
- Use the alternative text argument of `content` to provide alt text for screen readers. E.g. `content: url(cloud.svg) / "Save";`
- Use `content: "text" / "";` to prevent purely decorative text from being announced to screen readers.
- **DON'T** use an empty alt text argument for images --- they're already presentational by default. E.g. this is wrong: `content: url(cloud.svg) / "";`.
- **DON'T** use the alt text argument to describe emojis unless the description differs from the official emoji name. E.g. don't do `content: "🎉" / "celebration";`, but `content: "🎉" / "Yay!";` is fine.

**ONLY** use the alt text argument when the text is different than the primary value and is not already present in the DOM. I.e. this is wrong:

HTML:

```html
<button class="save">Save</button>
```

CSS:

```css
button.save::before {
  content: url(cloud.svg) / "Save";
}
```

A screen reader would read it out as "Save save".

## Fallback strategies

<iframe src="https:///frame/docs/modern-web-guidance/guides/accessibility/accessible-generated-content_f0c79bd51d4a665cf0eabf0e2d620629fec0b2c1552ebb4dad680b7502703be1.frame" class="framebox inherit-locale " allow="clipboard-write https://" allowfullscreen is-upgraded></iframe>

If your Baseline target includes browsers that do not support the `/` alternative text syntax, precede the declaration with a single-value `content` fallback so unsupported browsers do not drop the entire declaration as invalid CSS:

```css
.more-link::after {
  /* Fallback: render the glyph in browsers without `/` support
     (screen readers there will still announce it) */
  content: " →";
  content: " →" / "";
}
```

For non-empty alternative text (`content: url(...) / "..."`), a single-value `content: url(...)` fallback keeps the image visible in older browsers but drops its alt text. If that label is required in older browsers, put it in the DOM instead (e.g., via a visually hidden `<span>` or `aria-label`) and use a plain `content: url(...)` declaration without `/`.
Source: [accessible-generated-content guide on GitHub](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/guides/accessibility/accessible-generated-content/guide.md)