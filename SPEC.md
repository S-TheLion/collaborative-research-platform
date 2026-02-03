# GitHub Knowledge Project — Specification

## Overview
An open-source, community-driven knowledge repository on GitHub. Forkable, branchable, and monetizable without compromising openness.

## Architecture Decision: Static Site + Structured Markdown

### Why Markdown + Static Site
- **Low barrier:** Contributors only need to know Markdown + Git
- **Portable:** Content isn't locked into any platform
- **Versioned:** Full Git history for every change
- **Forkable:** Anyone can fork and build on it
- **Searchable:** GitHub search works natively, plus we can add Algolia/MeiliSearch

### Recommended Stack
| Layer | Tool | Why |
|-------|------|-----|
| Content | Markdown files in Git | Universal, versioned |
| Site Generator | Docusaurus or MkDocs Material | Best docs UX, great search |
| Hosting (free) | GitHub Pages or Vercel | Zero cost for open tier |
| Search | Built-in + optional Algolia | Fast full-text search |
| CI/CD | GitHub Actions | Auto-build on merge |
| Discussions | GitHub Discussions | Community stays in-repo |

## Proposed Repo Structure
```
knowledge-base/
├── README.md                 # Project intro, how to use
├── CONTRIBUTING.md            # How to contribute
├── CODE_OF_CONDUCT.md         # Community standards
├── LICENSE                    # MIT or CC-BY-4.0
├── docs/
│   ├── index.md              # Home page
│   ├── getting-started.md    # Quick start guide
│   └── {topic}/
│       ├── index.md          # Topic overview
│       ├── subtopic-1.md     # Individual articles
│       └── subtopic-2.md
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── new-article.md    # Template for suggesting content
│   │   ├── correction.md     # Template for fixes
│   │   └── discussion.md     # Template for open questions
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       ├── build.yml         # Build & deploy site
│       ├── lint.yml          # Markdown lint + link check
│       └── welcome.yml       # Auto-welcome first contributors
├── scripts/
│   └── validate.py           # Content validation (links, format)
└── docusaurus.config.js      # Or mkdocs.yml — site config
```

## Contribution Flow
1. **Fork** the repo
2. **Create branch** for your changes
3. **Write/edit** Markdown articles following the template
4. **Submit PR** — CI runs lint + link checks
5. **Review** by maintainers (2 approvals for new topics, 1 for fixes)
6. **Merge** → auto-deploys to live site

## Governance Model
- **Maintainers:** Philip + trusted contributors (earned via consistent quality PRs)
- **Topic Leads:** Subject-matter experts who own review for their domain
- **Community:** Anyone can suggest, discuss, contribute via Issues/PRs/Discussions

## Monetization: Open Core + Hosted Service
The knowledge stays **fully open** (CC-BY-4.0). Revenue from:

1. **Hosted Platform** (Phase 2)
   - Better search, bookmarks, reading lists, progress tracking
   - API access for integrations
   - Team features (shared annotations, internal wikis)
2. **Newsletter/Digest** — Curated weekly updates (free tier + premium)
3. **GitHub Sponsors** — Direct community support

## Quality Standards
- Every article needs: title, author, date, tags, difficulty level
- Frontmatter template:
  ```yaml
  ---
  title: "Article Title"
  author: "contributor-handle"
  date: 2026-01-31
  tags: [tag1, tag2]
  difficulty: beginner | intermediate | advanced
  reviewed: false
  ---
  ```
- Minimum 300 words per article
- Sources/references required for factual claims
- Code examples must be tested and runnable

## Launch Checklist
- [ ] **Philip decides:** Subject matter / domain
- [ ] **Philip decides:** Target audience
- [ ] **Philip decides:** Repo name
- [ ] **Philip decides:** License (recommend CC-BY-4.0 for content)
- [ ] Create GitHub repo (public)
- [ ] Set up Docusaurus/MkDocs with chosen theme
- [ ] Write README, CONTRIBUTING, CODE_OF_CONDUCT
- [ ] Configure GitHub Actions (build, lint, welcome bot)
- [ ] Create 3-5 seed articles
- [ ] Deploy to GitHub Pages / Vercel
- [ ] Set up GitHub Discussions
- [ ] Announce / share

## Decisions Needed from Philip
1. **What topic/domain?** (tech, finance, health, ultrarunning, something else?)
2. **Who's the audience?** (developers, general public, niche community?)
3. **Repo name?** (e.g., `knowledge-base`, `{topic}-wiki`, something catchy?)
4. **License preference?** (CC-BY-4.0 recommended for content)
5. **Solo start or invite co-maintainers from day 1?**
