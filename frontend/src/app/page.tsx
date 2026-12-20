"use client";

import Link from "next/link";
import { ArrowRight, BookOpenCheck, Check, FileCheck2, Languages, Leaf, LibraryBig, SearchCheck, Sparkles, TicketCheck, TrendingUp } from "lucide-react";
import BrandLogo from "@/components/BrandLogo";
import ThemeToggle from "@/components/ThemeToggle";
import MagneticButton from "@/components/MagneticButton";
import { LanguageSelector, useLanguage } from "@/context/LanguageContext";

export default function Home() {
  const { t } = useLanguage();
  const features = [
    { icon: Sparkles, title: t("feature1Title"), text: t("feature1Body") },
    { icon: SearchCheck, title: t("feature2Title"), text: t("feature2Body") },
    { icon: FileCheck2, title: t("feature3Title"), text: t("feature3Body") },
    { icon: BookOpenCheck, title: t("feature4Title"), text: t("feature4Body") },
    { icon: TicketCheck, title: t("feature5Title"), text: t("feature5Body") },
    { icon: LibraryBig, title: t("feature6Title"), text: t("feature6Body") },
  ];
  return <main className="landing">
    <header className="landing-nav">
      <BrandLogo />
      <nav className="landing-links" aria-label={t("mainNavigation")}>
        <a href="#features">{t("navFeatures")}</a><a href="#student-tools">{t("navStudentTools")}</a><a href="#scholarships">{t("studentNavScholarships")}</a><a href="#multilingual">{t("navMultilingual")}</a>
      </nav>
      <div className="landing-actions"><LanguageSelector /><ThemeToggle /><Link className="login-link" href="/login">{t("signIn")}</Link><MagneticButton href="/login" className="btn">{t("getStartedFree")} <ArrowRight size={16} /></MagneticButton></div>
    </header>

    <section className="hero" id="student-tools">
      <div className="hero-copy">
        <span className="eyebrow"><Check size={15} /> {t("heroBadge")}</span>
        <h1>{t("heroTitle")}<br /><em>{t("heroTitleEmphasis")}</em></h1>
        <p className="hero-description">{t("heroSubtitle")}</p>
        <div className="hero-actions"><MagneticButton href="/login" className="btn">{t("askCampusAI")} <ArrowRight size={17} /></MagneticButton><MagneticButton href="#scholarships" className="btn btn-outline">{t("exploreScholarships")}</MagneticButton></div>
        <ul className="trust-list"><li><Check /> {t("trustProspectus")}</li><li><Check /> {t("trustLanguages")}</li><li><Check /> {t("trustEligibility")}</li></ul>
      </div>
      <div className="preview-wrap" aria-label={t("dashboardPreview")}>
        <div className="float-badge accuracy"><TrendingUp size={16} /> <strong>99.4%</strong><span>{t("citedAccuracy")}</span></div>
        <div className="preview-card">
          <div className="preview-card-head"><span className="live-dot">{t("liveProspectus")}</span><span className="preview-date">2026–27</span></div>
          <div className="progress-ring"><div><strong>100%</strong><span>{t("verifiedAnswers")}</span></div></div>
          <h2>{t("guidanceTrust")}</h2><p className="preview-note">{t("handbookGrounding")}</p>
          <div className="progress-list"><div><span>{t("programmeFees")}</span><b>100%</b><i><u style={{ width: "100%" }} /></i></div><div><span>{t("scholarshipEligibility")}</span><b>94%</b><i><u style={{ width: "94%" }} /></i></div><div><span>{t("adminChecklists")}</span><b>100%</b><i><u style={{ width: "100%" }} /></i></div></div>
        </div>
        <div className="float-badge languages"><Languages size={17} /><div><strong>{t("languageCount")}</strong><small>EN · HI · MR · GU · TA</small></div></div>
      </div>
    </section>

    <section className="feature-section" id="features">
      <div className="section-heading"><span className="eyebrow"><Leaf size={15} /> {t("featureEyebrow")}</span><h2>{t("featuresTitle")}<br />{t("featuresTitleEmphasis")}</h2><p>{t("featuresSubtitle")}</p></div>
      <div className="feature-grid">{features.map(({ icon: Icon, title, text }, i) => <article className="feature-card" id={i === 1 ? "scholarships" : i === 0 ? "multilingual" : undefined} key={title}><div className="feature-icon"><Icon size={21} /></div><h3>{title}</h3><p>{text}</p><span className="feature-number">0{i + 1}</span></article>)}</div>
      <div className="closing-cta"><div><span className="eyebrow">{t("nextStep")}</span><h2>{t("footerTagline")}</h2></div><MagneticButton href="/login" className="btn">{t("getStartedFree")} <ArrowRight size={17} /></MagneticButton></div>
    </section>
    <footer className="landing-footer"><BrandLogo compact /><span>Campus Compass · {t("footerTagline")}</span><Link href="/login">{t("signIn")}</Link></footer>
  </main>;
}
