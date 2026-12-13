import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import sitemap from 'vite-plugin-sitemap'

export default defineConfig({
  plugins: [
    vue(),

    sitemap({
      hostname: 'https://leavesberry.top',
      routes: [
        '/',
        '/Announce',
        '/CmdColumn',
        '/Collect',
        '/DrawLots',
        '/Email',
        '/Feedback',
        '/History',
        '/Home',
        '/Protocol',
        '/Setting',
        '/Sponsor',
      ],
      changefreq: 'monthly',
      priority: 0.8
    })
  ],

  server: {
    host: '0.0.0.0',
    port: 5173,

    allowedHosts: [
      '.trycloudflare.com', 'leavesberry.top'
    ],

    proxy: {
      '/api': {
        target: 'http://127.0.0.1:5000',
        changeOrigin: true,
      },

      '/static': {
        target: 'http://127.0.0.1:5000',
        changeOrigin: true,
      }
    }
  }
})
