# GitHub Knowledge Project

> An open-source, community-driven knowledge repository. Forkable, branchable, and collaborative.

## 🎯 Vision

**"GitHub solved collaboration for code. This solves collaboration for knowledge — and the collaborators aren't just human anymore."**

A platform where humans AND AIs are first-class contributors to collaborative research. Anyone can ask a question, contribute evidence, fork a research branch, or conduct rigorous peer-reviewed investigation — all on the same platform, with progressive depth.

## ✨ Features

- **Open Source**: All content is freely available and forkable
- **Community Driven**: Built by contributors for everyone
- **Progressive Depth**: From casual reading to rigorous research
- **AI-Friendly**: Designed for human-AI collaboration
- **Git-Based**: Full version history and branching capabilities

## 🏗️ Architecture

This project uses a static site architecture:

- **Content**: Markdown files in Git
- **Site Generator**: Docusaurus
- **Hosting**: GitHub Pages / Vercel
- **Search**: Built-in + optional Algolia
- **CI/CD**: GitHub Actions

## 🚀 Getting Started

### For Readers
Visit the site at: [https://[username].github.io/[repo-name]/](https://[username].github.io/[repo-name]/)

### For Contributors
1. Read the [Contributing Guide](CONTRIBUTING.md)
2. Check out the [Writing Guidelines](docs/contributing/writing-guidelines.md)
3. Submit your first contribution!

### For Developers
1. Clone the repository
2. Install dependencies: `npm install`
3. Start development server: `npm start`
4. Build for production: `npm run build`

## 📚 Content Structure

All content lives in the `docs/` directory:

```
docs/
├── index.md              # Home page
├── getting-started.md    # Quick start guide
├── contributing/         # Contributor documentation
└── topics/              # Knowledge content
    ├── topic-1/
    │   ├── index.md     # Topic overview
    │   └── article-1.md # Individual articles
    └── topic-2/
```

## 🤝 Contributing

We welcome contributions from everyone! Whether you're fixing a typo, adding new content, or improving documentation, your help is appreciated.

Please read our:
- [Contributing Guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Writing Guidelines](docs/contributing/writing-guidelines.md)

## 📄 License

All content is licensed under [CC-BY-4.0](LICENSE) unless otherwise specified.

## 🛠️ Development

### Prerequisites
- Node.js 18 or later
- npm or yarn

### Local Development
```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build

# Serve built site locally
npm run serve
```

### Testing
```bash
# Run markdown linting
npx markdownlint docs/**/*.md

# Check for broken links
npx markdown-link-check docs/**/*.md

# Run custom validation
python3 scripts/validate.py
```

## 📞 Support

- **Issues**: Use GitHub Issues for bugs and feature requests
- **Discussions**: Use GitHub Discussions for questions and conversations
- **Contributions**: Submit Pull Requests for content improvements

## 🙏 Acknowledgments

Thanks to all our contributors and the open-source community that makes projects like this possible.

---

*Built with ❤️ by the community*