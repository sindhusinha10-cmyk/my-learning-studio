/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  output: 'standalone',
  images: {
    unoptimized: true,
  },
  async rewrites() {
    return [
      {
        source: '/api/subjects',
        destination: 'http://127.0.0.1:8089/api/subjects',
      },
      {
        source: '/api/subjects/:slug/chapters',
        destination: 'http://127.0.0.1:8089/api/subjects/:slug/chapters',
      },
      {
        source: '/api/step1/prepared-toc/accept',
        destination: 'http://127.0.0.1:8089/api/step1/prepared-toc/accept',
      },
      {
        source: '/api/pipeline/reports',
        destination: 'http://127.0.0.1:8089/api/pipeline/reports',
      },
      {
        source: '/api/polity/:path*',
        destination: 'http://127.0.0.1:8089/api/:path*',
      },
      {
        source: '/api/backend/:path*',
        destination: 'http://127.0.0.1:8089/api/:path*',
      },
      {
        source: '/fastapi/:path*',
        destination: 'http://127.0.0.1:8089/:path*',
      },
      {
        source: '/polity-book/:path*',
        destination: 'http://127.0.0.1:8089/book/:path*',
      },
    ];
  },
};

module.exports = nextConfig;
