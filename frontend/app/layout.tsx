import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Jewellery ERP',
  description: 'Premium ERP for jewellery operations.'
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>{children}</body>
    </html>
  );
}
