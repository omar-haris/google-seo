<!-- source: https://developer.chrome.com/docs/modern-web-guidance/guides/css/responsive-design -->
<br />

Web features: [Container queries (size)](https://webstatus.dev/features/container-queries) [Small, large, and dynamic viewport units](https://webstatus.dev/features/viewport-unit-variants) [aspect-ratio](https://webstatus.dev/features/aspect-ratio) [min(), max(), and clamp()](https://webstatus.dev/features/min-max-clamp) [Viewport units](https://webstatus.dev/features/viewport-units)

> [!NOTE]
> **Note:** These guides are authored for AI coding agents (apologies for the robotic tone!). To have your coding agent adopt these patterns automatically, check out [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance).

## Overall best practices

- Use `@container` queries to create component-driven responsive layouts that adapt to their parent container's size rather than the viewport. See [Size Aware Styling](https://developer.chrome.com/docs/modern-web-guidance/guides/css/size-aware-styling.md.txt) for more details.
- Use dynamic viewport units (`dvh`, `dvw`) instead of `vh`/`vw` to prevent layout breakage when mobile browser UI elements (like address bars) appear or disappear.
- Use `aspect-ratio` for media elements (like `<img>` and `<video>`) to reserve space during loading and prevent Cumulative Layout Shift (CLS).

For the layout mechanics behind responsive UI (flexbox, grid, container query units, viewport units), see [CSS Layouts and Responsive Design](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css-layout.md.txt).

## Responsive typography

- **DO** combine viewport-relative and font-relative units in `clamp()` for font sizes that scale with the viewport size while ensuring they stay within a desired range. For example, `clamp(2rem, 1rem + 5vw, 4rem)`. Adjust the proportion of viewport-relative and font-relative units to control how quickly the font-size changes. Use font-relative minimum and maximum values, and keep the maximum no more than 2.5 times the minimum. Viewport units don't grow when users zoom, so the text only grows once its minimum overtakes the viewport-based value; with a maximum no more than 2.5 times the minimum, browser zoom, which goes up to 500%, can still resize the text to 200% (WCAG 1.4.4 Resize Text requires text to resize up to 200% without loss of content or functionality).
- **DON'T** use `vw` alone for font-size without `clamp()`, as it can scale text too small or too large on extreme screens.

To scale type and spacing with the container instead of the viewport, see [Fluid Scaling](https://developer.chrome.com/docs/modern-web-guidance/guides/css/fluid-scaling.md.txt).
Source: [responsive-design guide on GitHub](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/guides/css/responsive-design/guide.md)