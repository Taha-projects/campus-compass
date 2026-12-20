import type { Metadata } from "next";
import "./globals.css";
import { LanguageProvider } from "@/context/LanguageContext";
import LocalizedMetadata from "@/components/LocalizedMetadata";
import { ThemeProvider } from "@/context/ThemeContext";

export const metadata: Metadata = {
  title: "Campus Compass | Find Your Way. Shape Your Future.",
  description: "A trusted campus guide for academic answers, scholarships, and student services.",
};
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body><ThemeProvider><LanguageProvider><LocalizedMetadata />{children}</LanguageProvider></ThemeProvider></body></html>;
}
