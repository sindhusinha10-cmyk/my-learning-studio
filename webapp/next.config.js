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
        source: '/api/polity/:path*',
        destination: 'http://127.0.0.1:8095/api/:path*',
      },
      {
        source: '/api/backend/:path*',
        destination: 'http://127.0.0.1:8095/api/:path*',
      },
      {
        source: '/fastapi/:path*',
        destination: 'http://127.0.0.1:8095/:path*',
      },
      {
        source: '/polity-book/:path*',
        destination: 'http://127.0.0.1:8095/book/:path*',
      },
    ];
  },
};

module.exports = nextConfig;
