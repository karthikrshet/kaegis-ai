import { MetadataRoute } from 'next';

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: '*',
      allow: '/',
      disallow: ['/api/', '/dashboard/settings/secrets'],
    },
    sitemap: 'https://aegis.ai/sitemap.xml',
  };
}
