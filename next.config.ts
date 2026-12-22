import type { NextConfig } from 'next';
const pages = process.env.ATIV_GITHUB_PAGES === '1';
const nextConfig: NextConfig = pages ? {
 output: 'export', trailingSlash: true,
 basePath: process.env.NEXT_PUBLIC_BASE_PATH || '',
 images: { unoptimized: true },
} : {};
export default nextConfig;
