/** Prefix local assets and navigation for GitHub project Pages. */
export function sitePath(path: string): string {
 const base = process.env.NEXT_PUBLIC_BASE_PATH || '';
 if (base && (path === base || path.startsWith(base + '/'))) return path;
 return path.startsWith('/') && !path.startsWith('//') ? base + path : path;
}
