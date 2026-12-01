<!-- source: https://developer.chrome.com/docs/modern-web-guidance/guides/css/css -->
<br />

Web features: [currentColor](https://webstatus.dev/features/currentcolor) [inherit](https://webstatus.dev/features/inherit-value) [initial](https://webstatus.dev/features/initial-value) [unset](https://webstatus.dev/features/unset-value) [revert](https://webstatus.dev/features/revert-value) [em unit](https://webstatus.dev/features/em-unit) [Container queries (size)](https://webstatus.dev/features/container-queries) [Logical properties](https://webstatus.dev/features/logical-properties) [Cascade layers](https://webstatus.dev/features/cascade-layers) [:where()](https://webstatus.dev/features/where) [:is()](https://webstatus.dev/features/is) [:has()](https://webstatus.dev/features/has) [:nth-child() of \<selector\>](https://webstatus.dev/features/nth-child-of) [@scope](https://webstatus.dev/features/scope) [Nesting](https://webstatus.dev/features/nesting) [Custom properties](https://webstatus.dev/features/custom-properties) [Popover](https://webstatus.dev/features/popover) [corner-shape](https://webstatus.dev/features/corner-shape) [border-radius](https://webstatus.dev/features/border-radius)

> [!NOTE]
> **Note:** These guides are authored for AI coding agents (apologies for the robotic tone!). To have your coding agent adopt these patterns automatically, check out [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance).

These guidelines provide a high-density reference for writing maintainable and standard-compliant CSS.

- [1. Foundations](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#1_foundations)
- [2. Inheritance and The Cascade](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#2_inheritance_and_the_cascade)
- [3. Selectors and scoping](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#3_selectors_and_scoping)
  - [Prefer CSS selectors over JS for complex element targeting](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#prefer_css_selectors_over_js_for_complex_element_targeting)
  - [Use `:is()` (or `:where()`) instead of CSS rule duplication for fallbacks](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#use_is_or_where_instead_of_css_rule_duplication_for_fallbacks)
  - [Avoid overmatching](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#avoid_overmatching)
  - [Use `:not()` instead of overrides to exclude irrelevant states/targets](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#use_not_instead_of_overrides_to_exclude_irrelevant_statestargets)
  - [Prefer `@scope` over `:not()` for excluding (potentially deeply nested) subtrees](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#prefer_scope_over_not_for_excluding_potentially_deeply_nested_subtrees)
  - [Overrides are fine for specialization](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#overrides_are_fine_for_specialization)
  - [No global resets](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#no_global_resets)
  - [Nesting and scoping](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#nesting_and_scoping)
- [4. Interactivity](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#4_interactivity)
- [5. Design Tokens and Theming](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#5_design_tokens_and_theming)
  - [Theming](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#theming)
- [6. Responsive design](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#6_responsive_design)
- [7. Typography](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#7_typography)
- [8. Visual effects](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#8_visual_effects)
- [9. Shapes](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#9_shapes)
- [10. Transitions \& animations](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#10_transitions_animations)
- [11. Generated content](https://developer.chrome.com/docs/modern-web-guidance/guides/css/css#11_generated_content)

## 1. Foundations

Be allergic to knowledge duplication. Prefer variables over repetition, but whenever possible, prefer built-in conventions such as:

- `currentColor` instead of defining a variable and setting `color` to it
- The `inherit` keyword instead of defining a variable on the parent and using it on the same property across parent and child.
- `em` units instead of `font-size: var(--size)`
- `cqw`/`cqh` (or their logical versions --- `cqi`/`cqb`) units instead of repeating box model values.
- Code duplication is not knowledge duplication. The goal is robustness and maintainability, not saving characters.
- Prefer **logical properties and values** over physical ones (e.g. `margin-inline-start` instead of `margin-left`) so that styles adapt to different writing modes and orientations. Even if the page author does not plan to localize, external translation tools often display translated text in context.
- Do not use logical properties indiscriminately --- ask yourself "would I want this to flip in RTL?" --- if the answer is no, use the physical property instead.
- Consider different viewing modes (dark mode, high contrast mode), different viewport sizes, and different input modes (touch, keyboard, pointer).

## 2. Inheritance and The Cascade

**Avoid** introducing BEM naming conventions to manage specificity.
Instead, use modern CSS features such as cascade layers and `:where()` to make cascade behavior predictable and follow author intent.

Use cascade layers (`@layer`) to define explicit priority zones (e.g., `reset`, `base`, `theme`, `components`, `utilities`), and declare their order upfront (e.g. `@layer reset, base, theme, components, utilities;`).
Within each layer, use `:where()` to make selectors only compete based on meaningful signals, not incidental filters (`:not()` edge cases, remote ancestors, etc.) or for one-off easily overridable defaults.

Use keywords like `inherit`, `initial`, `unset`, or `revert` instead of explicit values to improve maintainability and better express intent.
Examples:

- When specifying a transition on a child that should match the parent's `transition-*` properties, instead of repeating the transition properties on the child, use `transition: inherit` (reduce duplication, improve maintainability)
- Use `initial` to reset a property to its initial value instead of specifying the value explicitly (clearer expression of intent)

## 3. Selectors and scoping

Modern browser-native selectors reduce the need for preprocessors and complex state-tracking in JS.

### Prefer CSS selectors over JS for complex element targeting

- **DO** use `:has()` to style parents based on child state instead of managing classes in JS (e.g. `label:has(:checked)` instead of a manual `label.has-checked` class) For more information, see the guides at [Child State Based Styling](https://developer.chrome.com/docs/modern-web-guidance/guides/css/child-state-based-styling) and [Content Based Styling](https://developer.chrome.com/docs/modern-web-guidance/guides/css/content-based-styling).
- **DO NOT** nest `:has()` or use pseudo-elements inside it (browser API limitation)
- Use `:nth-child(<An+B> of <selector>)` when you need to style every n-th element of a certain type. E.g. `details:nth-child(1 of [open])` will style the first open `<details>` element it finds, whereas `details[open]:first-child` would style only the first child if and only if it was open.

### Use `:is()` (or `:where()`) instead of CSS rule duplication for fallbacks

**DO NOT** duplicate CSS rules to provide fallbacks for pseudo-classes that may not be supported --- use `:is()` or `:where()` instead and take advantage of their forgiving parsing rules.

    /* BAD: duplicate rules instead of using `:where()` */
    [popover]:popover-open {
      /* styles for native popovers */
    }
    [popover].\:popover-open {
      /* same styles again, for polyfilled popovers */
    }

    /* GOOD */
    [popover]:where(:popover-open, .\:popover-open) {
      /* same styles in one rule */
    }

Do NOT use this for pseudo-elements, as they are not supported in `:is()` or `:where()`.

### Avoid overmatching

Write selectors in a way that expresses *intent*.

#### Use `:not()` instead of overrides to exclude irrelevant states/targets

When the intent is to exclude certain states or elements that are fundamentally irrelevant, use `:not()`.

For example, to apply bottom borders between list items, don't do this:

    .fancy-list li {
      border-bottom: 1px solid silver;
    }

    .fancy-list li:last-child {
      border-bottom: none;
    }

This can unintentionally overwrite a desirable `border-bottom` set from another rule.
The actual intent was to only apply the bottom border to the non-last `li`s. The code above is a workaround that poorly expresses this intent. Instead, this expresses intent more clearly:

    .fancy-list li:not(:last-child) {
      border-bottom: 1px solid silver;
    }

Similarly, don't do this:

    button:hover {
      background: var(--color-blue);
    }

    button:disabled {
      background: var(--color-neutral);
    }

If we reorder the two rules, we will get a hover background on disabled buttons!
Instead, do this:

    button:hover:not(:disabled) {
      background: var(--color-blue);
    }

    button:disabled {
      background: var(--color-neutral);
    }

This works regardless of reordering, as the first rule does not overmatch.

If you *must* use an override (e.g. you are using an experimental container query and the `not` case is also the fallback), in some cases you may be able to use the `revert-layer` keyword to remove the value without coupling the override to specific values.
Note that this can only work if the value to fall back to is also layered.

#### Prefer `@scope` over `:not()` for excluding (potentially deeply nested) subtrees

While `:not()` + descendant selectors can exclude subtrees, this works poorly for deeply nested structures.
For example, `.card :not(.content *)` will not work as expected for nested cards.
`@scope` fixes this as it takes hierarchical proximity into account:

    @scope (.card) to (.content) {
      /* styles for elements inside .card but not inside .content */
    }

This will work as expected even for nested cards.

#### Overrides are fine for specialization

This is fine:

    button {
      background: var(--color-neutral);
    }

    button.primary {
      background: var(--color-blue);
    }

Both rules express legitimate *intent*: buttons are generally neutral, but primary ones are blue.

#### No global resets

**DO NOT** use global resets (styles on `*`) as they cannot be overridden by web components or lower-priority cascade layers (without `!important`). Instead, apply reset styles to specific element types and/or conditions.

### Nesting and scoping

Use native CSS nesting to group related styles to the extent it improves maintainability and readability.

Prefer `@scope` over nesting when proximity should matter more than pure specificity. This is common in selectors that can be nested in any order, but the closest matching one (in element -\> ancestor order) should win, e.g. theming classes.

For example this will not work as expected:

    .dark .invert { color-scheme: light }
    .light .invert { color-scheme: dark }

If `.invert` is nested within *both* `.dark` and `.light`, it will always resolve to dark mode as both rules have the same specificity.
Using `@scope` fixes this:

    @scope (.dark) {
      .invert { color-scheme: light }
    }

    @scope (.light) {
      .invert { color-scheme: dark }
    }

## 4. Interactivity

See [Accessibility Coding Guidelines](https://developer.chrome.com/docs/modern-web-guidance/guides/accessibility/accessibility) for focus rings, touch targets, and custom gestures.

## 5. Design Tokens and Theming

Use CSS custom properties on `:root` to define core design variables (colors, fonts, sizes, etc) used throughout the design, for visual consistency and to scale UI design across teams.
**DO NOT** specify nontrivial styling values inline. E.g. `background: transparent` or `padding: 0` is ok, but `background: #f06` or `padding: .3em` are not.
One exception is use cases where keeping code small and simple is far more important than long-term maintainability and evolution, such as testcases.

Typically these are organized in tiers, with each tier building upon the previous one. For example:

1. Tier 1: Literal design tokens (e.g. `--color-blue-10`, `--color-gray-90`, `--font-sans-serif`, `--size-xl` etc)
2. Tier 2: Semantic design tokens (e.g. `--color-accent`, `--color-neutral`, `--font-body`, `--font-heading` etc)
3. Tier 3: General UI design tokens (e.g. `--ui-border`, `--surface-bg-subtle` etc)
4. Tier 4: Component-specific design tokens (e.g. `--button-bg-primary-hover`, `--button-border-color-secondary` etc)

The smaller the scope of the use case, the fewer tiers it needs. E.g. a quick demo or toy app are fine with one tier. Do not overengineer.
Check for any existing conventions around naming and levels before inventing your own.

### Theming

- Dark mode: see [Dark mode](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/dark-mode) and [Component-specific light/dark themes](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-atoms/component-specific-light-dark-theme).
- Forced Colors Mode: see [Color](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/color).
- Generating tints and shades: see [Color](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/color).
- Theming browser-generated UI (selection, scrollbars, form controls): see [Theming browser-generated UI](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/browser-ui-theming).

## 6. Responsive design

See [Responsive design](https://developer.chrome.com/docs/modern-web-guidance/guides/css/responsive-design) for components that adapt to the space they are given, layouts that survive mobile browser UI appearing and disappearing, reserving space for media before it loads, and text that scales with the viewport.

## 7. Typography

See [Typography](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/typography) for guidelines around readability, accessibility, and aesthetics of text on Web UIs.

## 8. Visual effects

See [Visual effects](https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/visual-effects) for look \& feel enhancements such as conveying depth, texture, and elevation, blending layers, aesthetically pleasing gradients, and flexible pattern backgrounds.

## 9. Shapes

- Use `corner-shape: squircle` for more aesthetically pleasing curves as a progressive enhancement over regular rounded corners.
- Use elliptical `border-radius` (e.g., `10px / 20px`) for proportional curves without extra elements.

## 10. Transitions \& animations

See [Motion](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/motion). For rendering performance (`content-visibility`, containment), see [Performance](https://developer.chrome.com/docs/modern-web-guidance/guides/performance/performance).

## 11. Generated content

See [Accessible generated content](https://developer.chrome.com/docs/modern-web-guidance/guides/accessibility/accessible-generated-content) for adding decorative or supplementary content with CSS without breaking screen readers or copy-paste.
Source: [css guide on GitHub](https://github.com/GoogleChrome/modern-web-guidance-src/blob/main/guides/css/css/guide.md)