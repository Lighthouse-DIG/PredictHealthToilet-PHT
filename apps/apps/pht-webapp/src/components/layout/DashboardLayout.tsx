import { ReactNode } from 'react';
import { Header } from './Header';
import { Footer } from './Footer';
import { ImpersonationBanner } from './ImpersonationBanner';

interface DashboardLayoutProps {
  children: ReactNode;
}

export function DashboardLayout({ children }: DashboardLayoutProps) {
  return (
    <div className="flex min-h-screen flex-col bg-background">
      <ImpersonationBanner />
      <Header />
      <main className="container flex-1 px-4 py-6">
        {children}
      </main>
      <Footer />
    </div>
  );
}
