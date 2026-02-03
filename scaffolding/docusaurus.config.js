import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Knowledge Base',
  tagline: 'Multi-species collaborative research platform',
  favicon: 'img/favicon.ico',

  url: 'https://[USERNAME].github.io',
  baseUrl: '/[REPO-NAME]/',

  organizationName: '[USERNAME]',
  projectName: '[REPO-NAME]',

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
          editUrl: 'https://github.com/[USERNAME]/[REPO-NAME]/tree/main/',
          showLastUpdateAuthor: true,
          showLastUpdateTime: true,
        },
        blog: {
          showReadingTime: true,
          editUrl: 'https://github.com/[USERNAME]/[REPO-NAME]/tree/main/',
          blogSidebarTitle: 'Recent updates',
          blogSidebarCount: 'ALL',
        },
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      image: 'img/social-card.jpg',
      navbar: {
        title: 'Knowledge Base',
        logo: {
          alt: 'Knowledge Base Logo',
          src: 'img/logo.svg',
        },
        items: [
          {
            type: 'docSidebar',
            sidebarId: 'knowledgeSidebar',
            position: 'left',
            label: 'Knowledge',
          },
          {to: '/blog', label: 'Updates', position: 'left'},
          {to: '/contributors', label: 'Contributors', position: 'left'},
          {
            href: 'https://github.com/[USERNAME]/[REPO-NAME]',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Knowledge',
            items: [
              {
                label: 'Getting Started',
                to: '/docs/getting-started',
              },
              {
                label: 'Browse Topics',
                to: '/docs/category/topics',
              },
            ],
          },
          {
            title: 'Community',
            items: [
              {
                label: 'Discussions',
                href: 'https://github.com/[USERNAME]/[REPO-NAME]/discussions',
              },
              {
                label: 'Contributors',
                to: '/contributors',
              },
            ],
          },
          {
            title: 'More',
            items: [
              {
                label: 'Updates',
                to: '/blog',
              },
              {
                label: 'GitHub',
                href: 'https://github.com/[USERNAME]/[REPO-NAME]',
              },
            ],
          },
        ],
        copyright: `Built with Docusaurus. Content licensed under CC-BY-4.0.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
      },
      algolia: {
        // Algolia search configuration (optional, for later)
        // appId: 'YOUR_APP_ID',
        // apiKey: 'YOUR_SEARCH_API_KEY',
        // indexName: 'YOUR_INDEX_NAME',
        // contextualSearch: true,
      },
    }),
};

export default config;