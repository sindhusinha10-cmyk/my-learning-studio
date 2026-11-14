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
        source: '/polity/:path*',
        destination: '/polity/:path*',
      },
    ];
  },
};

module.exports = nextConfig;