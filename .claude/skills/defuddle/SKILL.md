---
name: defuddle
description: Extract clean markdown content from web pages using Defuddle CLI, removing clutter and navigation to save tokens. Use instead of WebFetch when the user provides a URL to read or analyze, for online documentation, articles, blog posts, or any standard web page. Do NOT use for URLs ending in .md — those are already markdown, use WebFetch directly.
---

# Defuddle

Use Defuddle CLI to extract clean readable content from web pages. Prefer over
WebFetch for standard web pages — it removes navigation, ads, and clutter,
reducing token usage.

Run it ad hoc via `npx` — do NOT `npm install -g defuddle`:

```bash
npx defuddle parse <url> --md
```

(`npx <pkg> ...` runs an npm package without a global install; see root
`CLAUDE.md`.)

## Usage

Always use `--md` for markdown output:

```bash
npx defuddle parse <url> --md
```

Save to file:

```bash
npx defuddle parse <url> --md -o content.md
```

Extract specific metadata:

```bash
npx defuddle parse <url> -p title
npx defuddle parse <url> -p description
npx defuddle parse <url> -p domain
```

Other sources — local file or piped HTML/stdin — work the same way:

```bash
npx defuddle parse page.html --md
curl -L <url> | npx defuddle parse --md
```

Custom User-Agent, for sites that 403 the default one:

```bash
npx defuddle parse <url> --md -u "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
```

## Output formats

| Flag        | Format                           |
| ----------- | -------------------------------- |
| `--md`      | Markdown (default choice)        |
| `--json`    | JSON with both HTML and markdown |
| (none)      | HTML                             |
| `-p <name>` | Specific metadata property       |

## CLI options

| Option                   | Alias | Description                                                             |
| ------------------------- | ----- | ------------------------------------------------------------------------ |
| `--output <file>`        | `-o`  | Write output to a file instead of stdout                                 |
| `--markdown`              | `-m`  | Convert content to markdown format                                       |
| `--md`                    |       | Alias for `--markdown`                                                   |
| `--json`                  | `-j`  | Output as JSON with metadata and content                                 |
| `--frontmatter`           | `-f`  | Prepend YAML frontmatter (title, author, source, etc.) to the output     |
| `--property <name>`      | `-p`  | Extract a specific property (e.g., title, description, domain)           |
| `--debug`                  |       | Enable debug mode                                                         |
| `--lang <code>`          | `-l`  | Preferred language (BCP 47, e.g. `en`, `fr`, `ja`)                       |
| `--user-agent <string>`  | `-u`  | Custom `User-Agent` header for HTTP requests (helps with 403 responses)  |

When no source argument is given, `defuddle parse` reads HTML from stdin; pass
`-` explicitly to force stdin input.
