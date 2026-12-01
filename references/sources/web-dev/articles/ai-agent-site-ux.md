<!-- source: https://web.dev/articles/ai-agent-site-ux -->
![Kasper Kulikowski](https://web.dev/images/authors/kaskulikowski.jpg) Kasper Kulikowski [X](https://twitter.com/i_am_kaspa) [GitHub](https://github.com/Kulikowski) [LinkedIn](https://www.linkedin.com/in/kasper-kulikowski) ![Omkar More](https://web.dev/images/authors/omkarmore.png) Omkar More [LinkedIn](https://www.linkedin.com/in/omkarmore)

<br />

Your website has a [new type of visitor](https://web.dev/articles/ai-agents.md.txt). Some human users
are pivoting from manual navigation to delegating goal-oriented journeys to AI
agents. Those autonomous systems can interpret input, plan, and execute actions
on behalf of a user.

However, many of our websites are designed to be beautiful for humans, with
complex hover-states, shifting layouts, and fluid motion. This is functionally
broken for agents.

## How agents view your site

Agents don't look at your website on a monitor. They operate on a
machine-readable representation of your site. The quality of this representation
determines their performance.

Agents can view your website in 3 primary ways: screenshots, raw HTML, and
the [accessibility tree](https://web.dev/articles/the-accessibility-tree.md.txt).

### Screenshots

The agent takes a snapshot of the rendered page and uses a
vision model to identify elements. Based on the screenshot, the agent can
recognize that a search bar at the top-right is a global search, while a box in
the middle is likely a form field. Visual cues can be helpful, as agents can use
color, size, and proximity to determine importance. A big **Delete** button will
likely be interpreted with more caution than a small "Help" link. However
analyzing screenshots can be slow and expensive (in terms of used tokens),
making it better as a backup when the structure is confusing.

### HTML

The agent analyzes the DOM and reads the HTML. It understands how elements are
nested, the logical hierarchy of the DOM tree, attributes like IDs and classes
that define structure, and raw data strings that form the site's informational
backbone. This helps the agent understand the relationship between elements.

If a **Buy Now** button is inside a product container, the agent assumes that
button belongs to *that* specific product.

### Accessibility tree

The accessibility tree is a browser-native API distills the DOM into what's
most important: roles, names, and states of interactive elements. It's the
page's semantic summary, used by assistive technology. For an AI agent, it
functions as a high-fidelity map that ignores the visual "noise" of CSS to
focus on pure utility. By interpreting this tree, an agent can learn the
functional intent of every toggle, slider, and input field.

> [!NOTE]
> **Note:** You can preview the [accessibility tree in Chrome DevTools](https://developer.chrome.com/docs/devtools/accessibility/reference#tree).

### WebMCP tools

[WebMCP](https://developer.chrome.com/docs/ai/webmcp/) is a proposed web
standard to bridge the gap between websites and agents, to share explicit
purpose and tasks to agents. This is done by defining *tools*, which are
JavaScript or HTML annotations. The agents interpret these tools faster and
more accurately than with standard actuation.

> [!CAUTION]
> **Caution:** WebMCP is in active development and may change.

WebMCP tools can be used for customer support, ecommerce, discovery, and more.
Some actions are sensitive, such as making a purchase. You can include a
command to request user interaction with a confirmation dialog.

Discover [WebMCP use cases](https://developer.chrome.com/docs/ai/webmcp/use-cases)
and how to [build effectictive tools](https://developer.chrome.com/docs/ai/webmcp/build-tools).

### Combined modalities

Relying on a single input creates a semantic gap. For example, in the DOM,
an agent might see a `<div>` without knowing you've actually configured this as
a functional button with CSS and JavaScript. With screenshots, it's possible an
agent may identify where that button sits on the screen, but it's still unaware
of the button's intended destination or action that it's designed to trigger.

Modern agents, therefore, combine multiple modalities. They use the DOM and
accessibility tree to get a clean, structured list of interactive elements,
and then cross-reference that with a visual rendering to understand layout,
grouping, and visual cues.

Our job is to provide clean signals across all these channels.

## Build agent-friendly websites

To help agents navigate your website, all actions that a human or agent must
take should be clearly reflected in the site interface. Here are some best
practices:

- **Avoid ghost elements**. Avoid transparent overlays that hide interactive elements. The visual analysis done by the agent might discard nodes that are covered, even if the node appears transparent.
- **Use semantic HTML** . Design actionable elements with [semantic HTML](https://web.dev/learn/accessibility/semantic-html). For example, use `<button>` and `<a>` tags over modified `<div>` and `<span>` elements. Agents recognize the former as interactive elements.
  - If you cannot use semantic HTML, always provide the element the appropriate `role` and `tabindex`. For example, `<div role="button">`.
  - Add the `for` attribute on `<label>` tags to link them to inputs. This helps the AI agent understand the purpose of a field by indicating the label text that is directly attached to the action string.
- **Use CSS for visual cues** . Set `cursor: pointer` in CSS, which is a strong signal for actionability.
- **Meet the minimum size for visual analysis**. Make sure any interactive elements required to complete an action are visible and larger than 8 square pixels, to avoid being filtered out in the model's visual analysis.
- **Ensure stable layout** . Agents that take screenshots will likely be confused if your website layout is constantly shifting, for example when an **Add to cart** button on product page is in different location for each product category.
- [**Create WebMCP tools**](https://developer.chrome.com/docs/ai/webmcp/build-tools) to define explicit tasks and actions for agents that support the API.

## Next steps

Everything we suggest to make a site "agent-ready" also makes sites better for
humans.

Making websites AI agents-friendly is an incentive to recommit to its
foundational principles of building well-structured, accessible, and semantic
websites.

- [**Audit your A11y Tree**](https://web.dev/learn/accessibility.md.txt): Use existing tools to ensure your site's hierarchy is machine-readable and stable.
- [**Read about WebMCP**](https://developer.chrome.com/docs/ai/webmcp/), a proposed web standard for helping websites interact with agents. The APIs are available for experimentation in production in Chrome, with an origin trial.