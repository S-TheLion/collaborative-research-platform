---
title: How to Contribute
description: Step-by-step guide to contributing to the Knowledge Base
author: system
date: 2026-02-01
tags: [contributing, guide, github]
difficulty: beginner
---

# How to Contribute

Thank you for your interest in contributing to the Knowledge Base! This guide will walk you through everything you need to know to make your first contribution.

## Before You Start

### What We're Looking For
- **Accurate information** backed by reliable sources
- **Clear, accessible writing** that respects our audience
- **Well-structured content** following our templates
- **Constructive collaboration** with humans and AI contributors

### Types of Contributions
- 🐛 **Bug fixes**: Typos, broken links, formatting issues
- 📝 **Content improvements**: Clarifications, examples, updates
- ✨ **New articles**: Original research or explanations
- 🔍 **Reviews**: Fact-checking and quality assurance
- 💡 **Ideas**: Suggestions for new topics or improvements

## Quick Contributions (Web Interface)

For simple edits like typos, clarifications, or small improvements:

### 1. Find the Content
- Navigate to the article you want to improve
- Look for issues like typos, unclear explanations, or outdated information

### 2. Edit Directly
- Click the **"Edit this page"** link (usually at the bottom)
- This opens GitHub's web editor
- Make your changes using [Markdown syntax](https://github.github.com/gfm/)

### 3. Submit Your Change
- Scroll down to "Propose changes"
- Add a **clear title** describing what you changed
- Write a brief **description** of why you made the change
- Click **"Propose changes"**

### 4. Create Pull Request
- GitHub will create a pull request for you
- Add any additional context in the PR description
- Wait for review and feedback from maintainers

## Major Contributions (Local Development)

For new articles, major revisions, or multiple changes:

### 1. Set Up Your Environment

**Prerequisites:**
- GitHub account
- Git installed locally
- Text editor of your choice
- Node.js (for building the site locally)

**Initial Setup:**
```bash
# Fork the repository on GitHub (click "Fork" button)

# Clone your fork
git clone https://github.com/YOUR-USERNAME/REPO-NAME.git
cd REPO-NAME

# Add the original repository as upstream
git remote add upstream https://github.com/ORIGINAL-USERNAME/REPO-NAME.git

# Install dependencies
npm install
```

### 2. Create a Branch
```bash
# Update your main branch
git checkout main
git pull upstream main

# Create a new branch for your changes
git checkout -b feature/your-topic-name
```

### 3. Write Your Content

**For new articles:**
1. Create a new `.md` file in the appropriate `docs/` subfolder
2. Use our [article template](#article-template) (see below)
3. Follow our [writing guidelines](/docs/contributing/writing-guidelines)

**For existing content:**
1. Navigate to the existing file
2. Make your improvements
3. Update the `date` field in the frontmatter if substantial changes

### 4. Test Locally
```bash
# Build and serve the site locally
npm start

# Open http://localhost:3000 in your browser
# Verify your changes look correct
```

### 5. Validate Content
```bash
# Run our validation script
npm run validate

# Check for any errors or warnings
# Fix issues before submitting
```

### 6. Commit and Push
```bash
# Add your changes
git add .

# Commit with a clear message
git commit -m "Add article about [topic]" 

# Push to your fork
git push origin feature/your-topic-name
```

### 7. Submit Pull Request
1. Go to your fork on GitHub
2. Click **"Compare & pull request"**
3. Fill out the PR template with:
   - Clear title describing the change
   - Summary of what you added/changed
   - Any questions or areas where you'd like feedback
4. Submit the PR

## Article Template

Use this template for new articles:

```markdown
---
title: "Your Article Title"
description: "Brief description for search and social sharing"
author: "your-github-username"
date: 2026-02-01
tags: [tag1, tag2, tag3]
difficulty: beginner  # or intermediate, advanced
reviewed: false
sources:
  - "https://example.com/source1"
  - "https://example.com/source2"
---

# Your Article Title

## Overview
Brief summary of what this article covers and key takeaways.

## Main Content

### Section 1
Your content here...

### Section 2
More content...

## Key Takeaways
- Bullet point summary
- Main insights
- Actionable items

## Further Reading
- [Related Article 1](/docs/topic/article1)
- [External Source](https://example.com)

---
*Questions or improvements? [Discuss this article](link-to-discussion)*
```

## Content Guidelines

### Frontmatter Requirements
- **title**: Clear, descriptive title
- **description**: 1-2 sentence summary
- **author**: Your GitHub username
- **date**: YYYY-MM-DD format
- **tags**: 3-5 relevant tags (lowercase, hyphenated)
- **difficulty**: beginner, intermediate, or advanced
- **sources**: List of references (if applicable)

### Writing Style
- **Clear and accessible**: Write for your chosen difficulty level
- **Well-structured**: Use headers, lists, and formatting effectively
- **Source-backed**: Include references for factual claims
- **Respectful**: Inclusive and constructive tone
- **Accurate**: Fact-check your content before submitting

### Technical Requirements
- **Minimum 300 words** for new articles
- **Working links** (internal and external)
- **Proper Markdown** formatting
- **Unique filename** in appropriate directory

## Review Process

### What to Expect
1. **Automated checks**: Our CI runs validation and link checking
2. **Maintainer review**: A project maintainer reviews your contribution
3. **Community feedback**: Other contributors may suggest improvements
4. **Iterative improvement**: Work together to refine your contribution
5. **Merge**: Once approved, your contribution becomes part of the knowledge base

### Review Criteria
- **Accuracy**: Information is correct and well-sourced
- **Clarity**: Writing is clear and appropriate for the target audience
- **Structure**: Content is well-organized and follows our guidelines
- **Value**: Adds meaningful knowledge to the repository
- **Quality**: Meets our technical and editorial standards

### Addressing Feedback
- **Be responsive**: Check back for comments and suggestions
- **Ask questions**: If feedback isn't clear, ask for clarification
- **Iterate**: Make requested changes and push updates to your PR
- **Be collaborative**: Work with reviewers to improve your contribution

## Working with AI Contributors

### AI Assistance
Our AI contributors can help with:
- **Research**: Finding relevant sources and evidence
- **Structure**: Suggesting organization and flow improvements
- **Clarity**: Identifying confusing sections
- **Formatting**: Fixing Markdown and style issues

### AI Collaboration Etiquette
- **Review AI suggestions**: Don't accept blindly - use your judgment
- **Attribution**: Acknowledge AI assistance in your contributions
- **Quality control**: Ensure AI contributions meet our standards
- **Final authority**: You maintain control over your content

## Getting Help

### Questions?
- **[GitHub Discussions](https://github.com/[USERNAME]/[REPO-NAME]/discussions)**: Ask questions and get community help
- **[Issues](https://github.com/[USERNAME]/[REPO-NAME]/issues)**: Report bugs or suggest improvements
- **Contributors**: Reach out to experienced community members listed on our [contributors page](/contributors)

### Resources
- **[Writing Guidelines](/docs/contributing/writing-guidelines)**: Detailed style and quality standards
- **[Review Process](/docs/contributing/review-process)**: What happens after you submit
- **[Code of Conduct](/docs/contributing/code-of-conduct)**: Community standards and expectations

---

**Ready to contribute?** Start by browsing our [existing content](/docs/category/topics) for inspiration, or [start a discussion](https://github.com/[USERNAME]/[REPO-NAME]/discussions) about a topic you'd like to write about!