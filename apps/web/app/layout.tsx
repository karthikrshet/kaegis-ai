import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Aegis AI Platform | Enterprise Open-Source AI Operating System',
  description: 'Build, deploy, monitor, govern, and scale secure AI Agents, RAG pipelines, LLMOps workflows, and Responsible AI systems.',
  keywords: ['Enterprise AI', 'AI Agents', 'RAG', 'LLMOps', 'MLOps', 'Responsible AI', 'AI Governance', 'LangGraph', 'Azure AI'],
  authors: [{ name: 'Aegis AI Team' }],
  metadataBase: new URL('https://aegis.ai'),
  openGraph: {
    title: 'Aegis AI Platform | Open-Source Enterprise AI OS',
    description: 'Enterprise AI OS for building secure, governed AI Agents and RAG applications.',
    url: 'https://aegis.ai',
    siteName: 'Aegis AI Platform',
    images: [
      {
        url: 'https://aegis.ai/og-image.png',
        width: 1200,
        height: 630,
        alt: 'Aegis AI Platform Dashboard',
      },
    ],
    locale: 'en_US',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Aegis AI Platform',
    description: 'Open-Source Enterprise AI Platform for Agents, RAG, and AI Governance.',
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'SoftwareApplication',
    name: 'Aegis AI Platform',
    applicationCategory: 'DeveloperApplication',
    operatingSystem: 'Linux, macOS, Windows',
    offers: {
      '@type': 'Offer',
      price: '0',
      priceCurrency: 'USD',
    },
    description: 'Enterprise AI Operating System for building secure, scalable AI Agents and RAG pipelines.',
  };

  return (
    <html lang="en" className="dark">
      <head>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
        />
      </head>
      <body className="min-h-screen bg-darkbg text-slate-100 font-sans antialiased">
        {children}
      </body>
    </html>
  );
}
