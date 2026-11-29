import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "OmniTriage AI",
  description: "Clinical decision-support research prototype",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
