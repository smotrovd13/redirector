import tailwindcss from '@tailwindcss/vite';

export default defineNuxtConfig({
  modules: [
    '@nuxt/ui'
  ],
  vite: {
    plugins: [
      tailwindcss()
    ],
    build: {
      sourcemap: false
    }
  },
  css: [
    '~/app.css'
  ],
  imports: {
    dirs: [
      '~/models/**'
    ]
  },
  app: {
    rootAttrs: {
      id: 'app',
      class: 'app',
    },
    head: {
      title: 'REDIRECTOR',
      htmlAttrs: { lang: 'ru' },
      script: [{
        defer: true,
        'src': 'https://metrika.codelogs.ru/script.js',
        'data-website-id': '25123e1e-f6d9-4794-ae34-7d355923059b'
      }],
      link: [
        {
          rel: 'manifest',
          href: '/app/manifest.json'
        },
        {
          rel: 'icon',
          type: 'image/svg+xml',
          href: '/favicon/dark.svg',
          media: '(prefers-color-scheme: dark)' 
        },
        {
          rel: 'icon',
          type: 'image/svg+xml',
          href: '/favicon/ight.svg',
          media: '(prefers-color-scheme: light)' 
        },
      ],
      viewport: 'initial-scale=1, maximum-scale=1, width=device-width'
    },
  },
  hooks: {
    'pages:extend' (pages) {
      pages.splice(pages.findIndex(
        page => 
        page.name?.endsWith('-tabs') 
        || page.name?.endsWith('-page')
      ), 1)
    }
  },
  ssr: false,
  devtools: {
    enabled: false
  },
  ui: {
    colorMode: false
  },
  runtimeConfig: {
    public: { api: '' }
  },
  icon: {
    mode: 'svg',
    class: 'icon',
    provider: 'server',
    customCollections: [{
      prefix: 'assets',
      dir: './app/assets/icons',
    }],
  },
  compatibilityDate: '2025-11-01',
})