"use client";

import { useRouter, usePathname } from "next/navigation";
import { supabase } from "@/lib/supabase";
import { LanguageSelector, useLanguage } from "@/context/LanguageContext";
import BrandLogo from "@/components/BrandLogo";
import ThemeToggle from "@/components/ThemeToggle";
import SlidingTabs from "@/components/SlidingTabs";
import { MapPin } from "lucide-react";

export default function StudentNav() {
  const router = useRouter();
  const pathname = usePathname();
  const { t } = useLanguage();
  async function out() { await supabase.auth.signOut(); router.push("/"); }
  const items = [
    { value: "/student/chat", label: t("studentNavAssistant"), href: "/student/chat" },
    { value: "/student/scholarships", label: t("studentNavScholarships"), href: "/student/scholarships" },
    { value: "/student/checklists", label: t("studentNavChecklists"), href: "/student/checklists" },
    { value: "/student/support", label: t("studentNavSupport"), href: "/student/support" },
    { value: "/student/distance", label: t("studentNavDistance"), href: "/student/distance", icon: <MapPin size={14} aria-hidden="true"/> },
  ];
  return <header className="workspace-nav">
    <BrandLogo />
    <SlidingTabs items={items} active={pathname} ariaLabel={t("studentNavigation")} />
    <div className="workspace-nav-actions"><LanguageSelector /><ThemeToggle /><button className="btn btn-secondary" onClick={out}>{t("signOut")}</button></div>
  </header>;
}
