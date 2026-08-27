import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "NexaCRM — Enterprise CRM & AI Automation",
  description: "AI-Powered Customer Lifecycle Management Platform",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="antialiased min-h-screen bg-slate-950 text-slate-100">
        {children}
      </body>
    </html>
  );
}
